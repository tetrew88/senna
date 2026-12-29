"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorStateChanged
    target = ModMonitorTarget()
    mothers = (MonitorStateChanged, ModMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "modMonitorStateEvent",
        "event": "mod monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a mod monitor state changed event"
    }
