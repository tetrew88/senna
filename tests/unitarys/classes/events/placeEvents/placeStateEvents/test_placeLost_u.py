"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeLost import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeLost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceLost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceLost
    target = PlaceTarget()
    mothers = (PlaceStateEvent,)
    defaultValues = {
        "stateName": "placeType",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateEvent",
        "event": "place lost",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place lost event",
        "classDescription": "class contained all basic information/functinality of a place lost event"
    }