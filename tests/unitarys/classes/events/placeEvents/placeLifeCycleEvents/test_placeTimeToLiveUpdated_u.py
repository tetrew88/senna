"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceTimeToLiveUpdated
    target = PlaceTarget()
    mothers = (PlaceLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "placeLifeCycleEvent",
        "event": "place time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place time to live updated event",
        "classDescription": "class contained all basic information/functinality of a place time to live updated event"
    }