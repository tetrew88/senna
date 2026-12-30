"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomModificationDenied
    target = RoomTarget()
    mothers = (PlaceModificationDenied, RoomStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "roomStateEvent",
        "event": "room modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of room modification denied event",
        "classDescription": "class contained all basic information/functinality of a room modification denied event"
    }