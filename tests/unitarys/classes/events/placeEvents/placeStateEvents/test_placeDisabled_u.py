"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceDisabled
    target = PlaceTarget()
    mothers = (PlaceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeStateEvent",
        "event": "place disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place disabled event",
        "classDescription": "class contained all basic information/functinality of a place disabled event"
    }