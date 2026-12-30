"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceUpdated
    target = PlaceTarget()
    mothers = (PlaceLifeCycleEvent,)
    defaultValues = {
        "eventType": "placeLifeCycleEvent",
        "event": "place updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place updated event",
        "classDescription": "class contained all basic information/functinality of a place updated event"
    }