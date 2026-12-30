"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceEvent
    target = PlaceTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "placeEvent",
        "event": "place event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place event",
        "classDescription": "class contained all basic information/functinality of all place event of the core"
    }