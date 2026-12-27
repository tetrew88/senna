"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentTimeToLiveResetted
    target = SystemComponentTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (SystemComponentTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "systemComponentLifeCycleEvent",
        "event": "system component time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a system component time to live resetted event"
    }
