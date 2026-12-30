"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceConformityChecked
    target = PlaceTarget()
    mothers = (PlaceStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeStateEvent",
        "event": "place conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place conformity checked event",
        "classDescription": "class contained all basic information/functinality of a place conformity checked event"
    }