"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_placePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlacePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlacePriorityChanged
    target = PlaceTarget()
    mothers = (PlaceStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "placeStateEvent",
        "event": "place priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place priority changed event",
        "classDescription": "class contained all basic information/functinality of a place priority changed event"
    }