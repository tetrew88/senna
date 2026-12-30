"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeResponseNormalized import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeResponseNormalized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceResponseNormalized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceResponseNormalized
    target = PlaceTarget()
    mothers = (PlaceStateEvent,)
    defaultValues = {
        "stateName": "placeResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateEvent",
        "event": "place response normalized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place response normalized event",
        "classDescription": "class contained all basic information/functinality of a place response normalized event"
    }