"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorUnlocked
    target = ModMonitorTarget()
    mothers = (MonitorUnlocked, ModMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "modMonitorStateEvent",
        "event": "mod monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a mod monitor unlocked event"
    }
