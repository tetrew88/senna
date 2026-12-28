"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_modTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModTimeToLiveResetted
    target = ModTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ModTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "modLifeCycleEvent",
        "event": "mod time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a mod time to live resetted event"
    }
