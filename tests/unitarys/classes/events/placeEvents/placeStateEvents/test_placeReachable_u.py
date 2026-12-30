"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeReachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeReachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceReachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceReachable
    target = PlaceTarget()
    mothers = (PlaceStateEvent,)
    defaultValues = {
        "stateName": "placeType",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateEvent",
        "event": "place reachable",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place reachable event",
        "classDescription": "class contained all basic information/functinality of a place reachable event"
    }