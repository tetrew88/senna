"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorLocked
    target = ModMonitorTarget()
    mothers = (MonitorLocked, ModMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "modMonitorStateEvent",
        "event": "mod monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor locked event",
        "classDescription": "class contained all basic information/functinality of a mod monitor locked event"
    }
