"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceStateEvent
    target = PlaceTarget()
    mothers = (ClassStateEvent, PlaceEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateEvent",
        "event": "place state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place state event",
        "classDescription": "class contained all basic information/functinality of a place state event"
    }