from src.RidersPyTools_KC.Characters import CHR_ID_TO_NAME, CHR_ID_TO_DEFAULT_GEAR_NAME, ALL_TE_CHR_ID_TO_NAME, \
    ALL_TE_CHR_ID_TO_DEFAULT_GEAR_NAME, CHR_EGGMAN, CHR_E10R, CHR_E10G, CHR_SUPER_SONIC, CHR_METAL_SONIC, CHR_SONIC, \
    CHR_TAILS, CHR_KNUCKLES, CHR_SHADOW, CHR_JET

from src.RidersPyTools_KC.GameState import RaceState, ExitMethod, MODE_ID_TO_NAME, GameModes

from src.RidersPyTools_KC.Gears import GEAR_ID_TO_NAME, ALL_GEARS, GEAR_HANG_ON, GEAR_SUPER_HANG_ON, \
    GEAR_LIMITED_EDITION_HANG_ON, GEAR_BLUE_STAR_II, GEAR_CHAOS_EMERALD, GEAR_OPA_OPA, GEAR_CRAZY, GEAR_E_RIDER

from src.RidersPyTools_KC.Stages import STAGE_ID_TO_NAME
from src.RidersPyTools_KC.Archetypes import ARCH_ID_TO_NAME
from src.RidersPyTools_KC.Player import Player, DME
from src.RidersPyTools_KC.RidersObject import RidersObject
from src.RidersPyTools_KC.include.Constants import *

# Python imports
from pypresence import Presence, PyPresenceException
import time

# Polling interval in seconds for RPC to update.
RPC_UPDATE_INTV = 0.05

# For gears that are selected, you can click the small image to go to that info page.
INFO_URL_BASE = "https://sonicriders.info"

url_gear_trans_table = str.maketrans(
    {
        # Dashes are allowed for some gears. Others need direct exceptions.
        " ": None, # High Booster -> highbooster
        "'": None # Board '70 -> board70
    }
)

url_char_trans_table = str.maketrans(
    {
        # Dashes are allowed for some gears. Others need direct exceptions.
        " ": None, # High Booster -> highbooster
        "-": None,
        "'": None # Board '70 -> board70
    }
)

# Do this better than this, this is weird. Readable but weird.
# Some URLs are different from what name cleaning would allow.
URL_CHARACTER_NAME_EXCEPTION = {
    ALL_TE_CHR_ID_TO_NAME[CHR_EGGMAN]: "eggman",
    ALL_TE_CHR_ID_TO_NAME[CHR_E10R]: "e10r",
    ALL_TE_CHR_ID_TO_NAME[CHR_E10G]: "e10g",
    ALL_TE_CHR_ID_TO_NAME[CHR_SUPER_SONIC]: "exsupersonic",
    ALL_TE_CHR_ID_TO_NAME[CHR_METAL_SONIC]: "metalsonic"
}

URL_GEAR_NAME_EXCEPTION = {
    GEAR_ID_TO_NAME[GEAR_E_RIDER]: "erider", # All the other gears keep dashes, somehow.
    GEAR_ID_TO_NAME[GEAR_BLUE_STAR_II]: "bluestar2",
    GEAR_ID_TO_NAME[GEAR_OPA_OPA]: "opa",
    GEAR_ID_TO_NAME[GEAR_CRAZY]: "crazytaxi",
    GEAR_ID_TO_NAME[GEAR_HANG_ON]: "hangon",
    GEAR_ID_TO_NAME[GEAR_SUPER_HANG_ON]: "superhangon",
    GEAR_ID_TO_NAME[GEAR_LIMITED_EDITION_HANG_ON]: "leho",
}

URL_CHAOS_EMERALDS_NAMES = {
    ALL_TE_CHR_ID_TO_NAME[CHR_SONIC]: "supersonic", # Add SS variants later with ex-load support.
    ALL_TE_CHR_ID_TO_NAME[CHR_TAILS]: "supertails",
    ALL_TE_CHR_ID_TO_NAME[CHR_KNUCKLES]: "superknuckles",
    ALL_TE_CHR_ID_TO_NAME[CHR_SHADOW]: "supershadow",
    ALL_TE_CHR_ID_TO_NAME[CHR_METAL_SONIC]: "superneometalsonic",
    ALL_TE_CHR_ID_TO_NAME[CHR_JET]: "windmasterjet"
}

# For discord RPC asset cleaning
asset_trans_table = str.maketrans(
    {
    " ": "_", # Metal Sonic -> metal_sonic
    ".": None, # Dr. Eggman -> dr_eggman
    "-": None # e-10g -> e10g
    }
)

def url_gear_name_exception_replacement(name_to_replace, character_name):
    # Redirect all default gears to one page.
    if name_to_replace in ALL_TE_CHR_ID_TO_DEFAULT_GEAR_NAME.values():
        name_to_replace = "defaultgear"

    if name_to_replace in GEAR_ID_TO_NAME[GEAR_CHAOS_EMERALD]:
        name_to_replace = URL_CHAOS_EMERALDS_NAMES.get(character_name)

    if URL_GEAR_NAME_EXCEPTION.get(name_to_replace):
        name_to_replace = URL_GEAR_NAME_EXCEPTION[name_to_replace]
    return name_to_replace

def url_char_name_exception_replacement(name_to_replace):
    if URL_CHARACTER_NAME_EXCEPTION.get(name_to_replace):
        # Valid candidate for replacement
        name_to_replace = URL_CHARACTER_NAME_EXCEPTION[name_to_replace]

    return name_to_replace

def clean_name_for_url(character_name, gear_name):
    # Clean candidate name, attach to URL base.
    # If gear name is none, try character name
    if gear_name == "":
        # Use character instead
        character_name = url_char_name_exception_replacement(character_name)
        candidate_name = "/characters/" + str.translate(character_name, url_char_trans_table).lower()
    else:
        # If default gear, lead to that page.
        gear_name = url_gear_name_exception_replacement(gear_name, character_name)
        candidate_name = "/gears/" + str.translate(gear_name, url_gear_trans_table).lower()
    new_url = INFO_URL_BASE + candidate_name
    return new_url

def clean_asset_name(asset_name):
    # Account for spaces, periods, etc
    asset_name = str.translate(asset_name, asset_trans_table).lower()
    return asset_name

# Our globals to control if player will trigger RPC update
curr_char = ""
curr_gear = ""
curr_stage = ""
curr_mode = ""

def can_update_RPC(player, riders_object):
    # On main menus, always run this.
    # In races, we ignore this to run our lap checks.
    if riders_object.currentMode in {GameModes.FREE_RACE, GameModes.TIME_TRIAL}:
        return True

    global curr_char, curr_gear, curr_stage, curr_mode

    # We do this to prevent multiple polls on different frames.
    ig_char = str(player.character)
    ig_gear = str(player.extremeGear)
    ig_stage = str(riders_object.currentStage)
    ig_mode = str(riders_object.currentMode)

    char_changed = curr_char != ig_char
    gear_changed = curr_gear != ig_gear
    stage_changed = curr_stage != ig_stage
    mode_changed = curr_mode != ig_mode

    # On any of these changing, return true to proc it and update.
    if char_changed or gear_changed or stage_changed or mode_changed:
        curr_char = ig_char
        curr_gear = ig_gear
        curr_stage = ig_stage
        curr_mode = ig_mode
        return True

    return False

# Sends the RPC update out. We make this a func so we can call it in other places and loop rather than one ending only.
def send_RPC_update(RPC, player, RPC_params: dict):
    # Send the update to discord.
    RPC.update(
        details=RPC_params["details"],
        state=RPC_params["state"],
        large_image=RPC_params["large_image"],
        large_text=RPC_params["large_text"],
        small_image=RPC_params["small_image"],
        small_text=RPC_params["small_text"],
        small_url=RPC_params["small_url"],
        name=RPC_params["name"],
        # start=int(time.time())
    )


def RPC_loop(client_id):
    DME.hook()

    # Get P1's information
    player1 = Player(0)

    # These overrides are for TE 3.0.1
    # Add a command line param to enable/disable these maybe?
    object_overrides = {
        "ruleSettings": 0x804011d8,
        "countdownTimer": TE_PLAYER_PTR + 0x9704,  # For start of race
        "CurrentGameMode": 0x80556740,
        "geGame_ModeDetail": 0x80556744,
        "CurrentStage": 0x80556748,
        "ExitMethod": 0x80556760,
        "StageTimer": TE_PLAYER_PTR + 0x9700
    }
    ridersObject1 = RidersObject(object_overrides)

    RPC = Presence(client_id=client_id)  # Initialize the client class
    RPC.connect()  # Start the handshake loop

    while True:  # The presence will stay on as long as the program is running
        """
        Things to get:
        1. Game and mod version.
        2. Mode.
        3. Stage (and image). 
        4. Current time.
        5. If 1P, activity_type == "Playing". If 2P+, activity_type == "Competing"
        """

        """
        CHECKING CONDITIONS TO UPDATE PRESENCE:
        We only want this to update on certain conditions to prevent spam updates and/or slowdown.
        1. When a character/gear is updated.
        2. When a stage is updated.
        3. When a race is entered.
        """

        if not can_update_RPC(player1, ridersObject1):
            # If RPC should NOT be updated, continue instead.
            continue

        game_id = ridersObject1.gameID
        game_name = GAME_ID_TO_NAME[GameIDs(bytes(game_id))]

        current_mode_id = ridersObject1.currentMode
        current_mode = MODE_ID_TO_NAME[current_mode_id]

        if current_mode_id is GameModes.MAIN_MENU_MODE:
            state_string = "Mode Select"
        else:
            state_string = STAGE_ID_TO_NAME[ridersObject1.currentStage]

        current_lap = player1.currentLap

        # TODO: add TE-specific/other mod specific structs if vanilla characters don't check out.
        # Get game version with game_name variable from above, use that to select a dict
        try:
            character = ALL_TE_CHR_ID_TO_NAME[player1.character]
            cleaned_char_asset_name = clean_asset_name(character)
        except KeyError:
            character = str(player1.character)
            cleaned_char_asset_name = clean_asset_name(character)

        try:
            gear = GEAR_ID_TO_NAME[player1.extremeGear]
        except KeyError:
            gear = str(player1.extremeGear)
        
        if gear == GEAR_ID_TO_NAME[255]:
            # invalid gear
            small_string = str(character + ", selecting a gear.")
            small_image = cleaned_char_asset_name + "_default"
        elif gear == GEAR_ID_TO_NAME[0]:
            # If default gear, set string to char_default.
            # Characters with two words get underscores
            small_image = cleaned_char_asset_name + "_default"

            try:
                gear = ALL_TE_CHR_ID_TO_DEFAULT_GEAR_NAME[player1.character]
            except KeyError:
                gear = GEAR_ID_TO_NAME[0]
            small_string = str(character + " and " + gear)
        else:
            # TODO: use a translation map instead of multiple replacements
            small_image = gear.replace(" ", "_").lower()
            # Any extra characters like the apostrophe should also be removed for Board '70
            small_image = small_image.replace("'", "")
            # Covers e-rider
            small_image = small_image.replace("-", "_")
            small_string = str(character + " and " + gear)

        lap_string = ""
        if current_mode_id not in {GameModes.STAGE_SELECT,
                                   GameModes.BATTLE_MODE,
                                   GameModes.CUTSCENE_MODE,
                                   GameModes.MAIN_MENU_MODE}:
            lap_string = " - Race Start" if current_lap == 0 else " - Lap {}".format(current_lap)


        # Get in-game time for lap start.

        # Pack all attributes into a dict
        RPC_params = {
            "details": current_mode + lap_string,
            "state": state_string,
            "large_image": state_string.replace(" ", "_").lower(),
            "large_text": state_string,
            "small_image": small_image,
            "small_text": small_string,
            "small_url": clean_name_for_url(character, gear),
            "name": game_name
        }

        # Call the RPC update
        send_RPC_update(RPC, player1, RPC_params)

        time.sleep(RPC_UPDATE_INTV)  # Can only update rich presence every X seconds

if __name__ == "__main__":
    try:
        RPC_loop(1507118425951174706)
    except RuntimeError as e:
        print(e)