"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorLifeCycleEvent
    target = ModMonitorTarget()
    mothers = (MonitorLifeCycleEvent, ModMonitorEvent)
    defaultValues = {
        "eventType": "modMonitorLifeCycleEvent",
        "event": "mod monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a mod monitor life cycle event"
    }
