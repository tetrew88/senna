"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceStateChanged
    target = PlaceTarget()
    mothers = (PlaceStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateEvent",
        "event": "place state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place state changed event",
        "classDescription": "class contained all basic information/functinality of a place state changed event"
    }