"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorUnlocked
    target = SystemMonitorTarget()
    mothers = (MonitorUnlocked, SystemMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemMonitorStateEvent",
        "event": "system monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a system monitor unlocked event"
    }
