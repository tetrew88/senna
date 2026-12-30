"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceInitialized
    target = PlaceTarget()
    mothers = (PlaceLifeCycleEvent,)
    defaultValues = {
        "eventType": "placeLifeCycleEvent",
        "event": "place initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place initialized event",
        "classDescription": "class contained all basic information/functinality of a place initialized event"
    }