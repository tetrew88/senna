"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorTimeToLiveUpdated
    target = ModMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, ModMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "modMonitorLifeCycleEvent",
        "event": "mod monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a mod monitor time to live updated event"
    }
