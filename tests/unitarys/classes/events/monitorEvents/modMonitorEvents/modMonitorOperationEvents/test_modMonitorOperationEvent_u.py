"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorOperationEvent
    target = ModMonitorTarget()
    mothers = (MonitorOperationEvent, ModMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "modMonitorOperationEvent",
        "event": "mod monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor operation event",
        "classDescription": "class contained all basic information/functinality of a mod monitor operation event"
    }
