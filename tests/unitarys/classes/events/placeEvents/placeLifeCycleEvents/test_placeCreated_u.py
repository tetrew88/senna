"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceCreated
    target = PlaceTarget()
    mothers = (PlaceLifeCycleEvent,)
    defaultValues = {
        "eventType": "placeLifeCycleEvent",
        "event": "place created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place created event",
        "classDescription": "class contained all basic information/functinality of a place created event"
    }