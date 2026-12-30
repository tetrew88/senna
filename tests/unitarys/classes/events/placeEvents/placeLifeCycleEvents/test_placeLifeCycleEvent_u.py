"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceLifeCycleEvent
    target = PlaceTarget()
    mothers = (ClassLifeCycleEvent, PlaceEvent)
    defaultValues = {
        "eventType": "placeLifeCycleEvent",
        "event": "place life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place life cycle event",
        "classDescription": "class contained all basic information/functinality of a place life cycle event"
    }