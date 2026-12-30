"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeSlow import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeSlow_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceSlow

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceSlow
    target = PlaceTarget()
    mothers = (PlaceStateEvent,)
    defaultValues = {
        "stateName": "placeResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateEvent",
        "event": "place slow",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of place slow event",
        "classDescription": "class contained all basic information/functinality of a place slow event"
    }