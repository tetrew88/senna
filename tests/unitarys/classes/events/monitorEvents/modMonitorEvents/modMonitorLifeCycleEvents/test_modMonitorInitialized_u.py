"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorInitialized
    target = ModMonitorTarget()
    mothers = (MonitorInitialized, ModMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "modMonitorLifeCycleEvent",
        "event": "mod monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a mod monitor initialized event"
    }
