"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.roomAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomAccessDenied
    target = RoomTarget()
    mothers = (PlaceAccessDenied, RoomAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "roomAccessError",
        "event": "room access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of room access denied error",
        "classDescription": "class contained all basic information/functinality of a room access denied error"
    }