"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeDiscovered import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeDiscovered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceDiscovered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceDiscovered
    target = PlaceTarget()
    mothers = (PlaceStateEvent,)
    defaultValues = {
        "stateName": "placeType",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateEvent",
        "event": "place discovered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place discovered event",
        "classDescription": "class contained all basic information/functinality of a place discovered event"
    }