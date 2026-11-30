from .. import idol
from ..system import common
from ..system import reward
from ..system import user
from ..apworld import ap_client


class AnnounceStateResponse(common.TimestampMixin):
    present_cnt: int
    has_unread_announce: bool


@idol.register("announce", "checkState")
async def announce_checkstate(context: idol.SchoolIdolUserParams) -> AnnounceStateResponse:
    current_user = await user.get_current(context)

    slot_name = ap_client.slot_name[:10]
    if not any(ord(c) < 32 for c in slot_name):
        current_user.name = slot_name
    
    return AnnounceStateResponse(
        present_cnt=await reward.count_presentbox(context, current_user),
        has_unread_announce=False,  # TODO
    )
