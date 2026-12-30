"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomComparisonEvents.roomEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_roomEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the RoomEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = RoomEqualityChecked
    target = RoomTarget()
    mothers = (PlaceEqualityChecked, RoomComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "roomComparisonEvent",
        "event": "room equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room equality checked event",
        "classDescription": "class contained all basic information/functinality of a room equality checked event"
    }