"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorTimeToLiveResetted
    target = MonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "monitorLifeCycleEvent",
        "event": "monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a monitor time to live resetted event"
    }
