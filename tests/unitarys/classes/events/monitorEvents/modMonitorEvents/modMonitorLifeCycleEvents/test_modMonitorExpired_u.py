"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorExpired
    target = ModMonitorTarget()
    mothers = (MonitorExpired, ModMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "modMonitorLifeCycleEvent",
        "event": "mod monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor expired event",
        "classDescription": "class contained all basic information/functinality of a mod monitor expired event"
    }
