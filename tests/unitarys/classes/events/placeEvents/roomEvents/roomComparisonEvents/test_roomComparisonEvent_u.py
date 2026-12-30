"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomComparisonEvents.roomComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_roomComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the RoomComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = RoomComparisonEvent
    target = RoomTarget()
    mothers = (PlaceComparisonEvent, RoomEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "roomComparisonEvent",
        "event": "room comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room comparison event",
        "classDescription": "class contained all basic information/functinality of a room comparison event"
    }