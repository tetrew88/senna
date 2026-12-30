"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.roomAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomAccessError
    target = RoomTarget()
    mothers = (PlaceAccessError, RoomError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "roomAccessError",
        "event": "room access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of room access error",
        "classDescription": "class contained all basic information/functinality of all room access error of the core"
    }