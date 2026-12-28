"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModTimeToLiveUpdated
    target = ModTarget()
    mothers = (ModLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "modLifeCycleEvent",
        "event": "mod time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod time to live updated event",
        "classDescription": "class contained all basic information/functinality of a mod time to live updated event"
    }
