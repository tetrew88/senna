"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorStopped
    target = ModMonitorTarget()
    mothers = (MonitorStopped, ModMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "modMonitorOperationEvent",
        "event": "mod monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a mod monitor stopped event"
    }
