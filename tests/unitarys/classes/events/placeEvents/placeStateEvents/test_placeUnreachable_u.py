"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeUnreachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeUnreachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceUnreachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceUnreachable
    target = PlaceTarget()
    mothers = (PlaceStateEvent,)
    defaultValues = {
        "stateName": "placeType",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateEvent",
        "event": "place unreachable",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of place unreachable event",
        "classDescription": "class contained all basic information/functinality of a place unreachable event"
    }