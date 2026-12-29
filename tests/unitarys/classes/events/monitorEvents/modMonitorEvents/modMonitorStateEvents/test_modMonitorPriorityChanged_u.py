"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorPriorityChanged
    target = ModMonitorTarget()
    mothers = (MonitorPriorityChanged, ModMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "modMonitorStateEvent",
        "event": "mod monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a mod monitor priority changed event"
    }
