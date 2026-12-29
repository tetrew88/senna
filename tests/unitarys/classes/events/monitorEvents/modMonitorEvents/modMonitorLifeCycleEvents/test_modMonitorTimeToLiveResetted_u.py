"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorTimeToLiveResetted
    target = ModMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, ModMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "modMonitorLifeCycleEvent",
        "event": "mod monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a mod monitor time to live resetted event"
    }
