"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorEvent
    target = ModMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "modMonitorEvent",
        "event": "mod monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor event",
        "classDescription": "class contained all basic information/functinality of all mod monitor event of the core"
    }
