"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceExpired
    target = PlaceTarget()
    mothers = (PlaceLifeCycleEvent,)
    defaultValues = {
        "eventType": "placeLifeCycleEvent",
        "event": "place expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place expired event",
        "classDescription": "class contained all basic information/functinality of a place expired event"
    }