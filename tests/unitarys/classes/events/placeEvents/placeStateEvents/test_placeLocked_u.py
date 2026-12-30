"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceLocked
    target = PlaceTarget()
    mothers = (PlaceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeStateEvent",
        "event": "place locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place locked event",
        "classDescription": "class contained all basic information/functinality of a place locked event"
    }