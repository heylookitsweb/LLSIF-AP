from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, DefaultOnToggle, Visibility, OptionSet

class LiveCount(Range):
    """
    Number of unique Live Shows needed to be 'completed' to finish a game.
    Completion requirements are set further in the options.
    """

    display_name = "Goal Live Show Completion Count"

    range_start = 5
    range_end = 248
    default = 30

class LiveStartCount(Range):
    """
    Number of Live Shows that your new save starts with.
    """

    display_name = "Starting Live Show Count"

    range_start = 1
    range_end = 10
    default = 5

class LiveExtraCount(Range):
    """
    Number of Live Shows available to unlock beyond what is required to reach your goal.
    It is reccomended to keep this value low, to avoid having your goal available too early.
    """

    display_name = "Extra Live Show Count"

    range_start = 0
    range_end = 50
    default = 5

class IncludedGroups(OptionSet):
    """
    Select which idol group(s) you want to be included in the randomizer.
    Deselecting any group in this category will remove their Live Shows, Scouting Boxes, and Main Story checks from randomization.
    If no groups are selected, this option will be ignored.
    If your selected goal amount or included amount of songs is higher than the number of songs available in the pool,
    the counts will be lowered to make clearing your game possible.
    """

    display_name = "Included Idol Groups"

    valid_keys = ["Muse (μ's)","Aqours","Nijigasaki","Liella!"]
    default = ["Muse (μ's)","Aqours","Nijigasaki","Liella!"]
    valid_keys_casefold = False

class LiveDifficulty(Choice):
    """
    Minimum Live Show difficulty level needed to play for it to be checked.
    To send checks for a track, you must play the track on this difficulty or higher.
    """

    display_name = "Minimum Live Show Difficulty"

    option_easy = 1
    option_normal = 2
    option_hard = 3
    option_expert = 4
    default = option_easy

class LiveRank(Choice):
    """
    Checks will be included for achieving up to this rank on each Live Show track.
    Obtaining a rank will also send checks for every rank below it.
    To 'complete' a track, you must obtain at least the rank set here.
    If set to 'Any Rank', clearing a track with any rank will 'complete' it.
    """

    display_name = "Maximum Live Show Rank"

    option_any_rank = 0
    option_c_rank = 1
    option_b_rank = 2
    option_a_rank = 3
    option_s_rank = 4
    default = option_any_rank

class FullComboChecks(Choice):
    """
    Adds an additional check to each Live Show for achieving a Full Combo.
    None: Checks aren't added
    Optional: Checks are not required to release your game
    Required: You much get all Full Combo checks to release your game
    """

    display_name = "Full Combo Checks"

    option_none = 0
    option_optional = 1
    option_required = 2
    default = option_none

class MainStoryChecks(Toggle):
    """
    Add checks for reading unlocked Main Story chapters for μ's and Aqours.
    Not required for completion.
    """

    display_name = "Main Story Checks"

class ShopChecks(Range):
    """
    The number of AP Items (Location Checks) available to buy in the Sticker Shop.
    """

    display_name = "Sticker Shop Checks"

    range_start = 0
    range_end = 50
    default = 25

class FillerLoveGems(DefaultOnToggle):
    """
    Include filler items that give Love Gems.
    """

    display_name = "Love Gem Filler Items"

class FillerSupports(DefaultOnToggle):
    """
    Include filler items that give Support Units (N Girls).
    """

    display_name = "Support Unit Filler Items"

class IndividualDifficulty(Toggle):
    """
    Adds checks for reaching Live Show goals for each difficulty individually,
    rather than having a single set of checks for each track as a whole.
    To 'complete' a track, you must achieve your selected Score Rank on every included difficulty selected below.
    """

    display_name = "Individual Difficulty Checks"

class IncludedDifficulty(OptionSet):
    """
    If 'Individual Difficulty Checks' is on, select which difficulty levels you want to have checks assigned to.
    If no difficulties are chosen, 'Individual Difficulty Checks' will be ignored.
    """

    display_name = "Included Difficulties"

    valid_keys = ["Easy","Normal","Hard","Expert"]
    valid_keys_casefold = False

class SendDeathlinks(Toggle):
    """
    Losing a Live Show (Running out of Stamina or quitting early) will send a Deathlink to other players.
    """

    display_name = "Send Deathlinks"

class FullComboDeathlinks(Toggle):
    """
    Completing a Live Show without achieving a full combo will send a Deathlink to other players.
    """

    display_name = "Combo Break Deathlinks"

class Unitsanity(Toggle):
    """
    Adds a check for obtaining one of EVERY unit available from Scouting Boxes.
    (Will massively inflate the number of checks in your game, and is extremely luck-dependant.)
    This option is evil. Please do not turn this on.
    Not currently implemented.
    """

    display_name = "Unitsanity"
    visibility = Visibility.none

@dataclass
class LLSIFOptions(PerGameCommonOptions):
    live_count: LiveCount
    live_start_count: LiveStartCount
    live_extra: LiveExtraCount
    included_groups: IncludedGroups
    live_difficulty: LiveDifficulty
    live_rank: LiveRank
    fc_checks: FullComboChecks
    story_checks: MainStoryChecks
    shop_checks: ShopChecks
    filler_loveca: FillerLoveGems
    filler_supports: FillerSupports
    individual_difficulty: IndividualDifficulty
    included_difficulty: IncludedDifficulty
    send_deathlinks: SendDeathlinks
    fc_deathlinks: FullComboDeathlinks
    unitsanity: Unitsanity