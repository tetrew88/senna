"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomComparisonEvents.roomDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_roomDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the RoomDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = RoomDiffChecked
    target = RoomTarget()
    mothers = (PlaceDiffChecked, RoomComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "roomComparisonEvent",
        "event": "room diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room diff checked event",
        "classDescription": "class contained all basic information/functinality of a room diff checked event"
    }