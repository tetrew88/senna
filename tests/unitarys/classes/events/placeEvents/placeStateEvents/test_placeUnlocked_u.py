"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceUnlocked
    target = PlaceTarget()
    mothers = (PlaceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeStateEvent",
        "event": "place unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place unlocked event",
        "classDescription": "class contained all basic information/functinality of a place unlocked event"
    }