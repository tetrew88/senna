"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorStarted
    target = ModMonitorTarget()
    mothers = (MonitorStarted, ModMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "modMonitorOperationEvent",
        "event": "mod monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor started event",
        "classDescription": "class contained all basic information/functinality of a mod monitor started event"
    }
