"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceTimeToLiveResetted
    target = PlaceTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (PlaceTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "placeLifeCycleEvent",
        "event": "place time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a place time to live resetted event"
    }