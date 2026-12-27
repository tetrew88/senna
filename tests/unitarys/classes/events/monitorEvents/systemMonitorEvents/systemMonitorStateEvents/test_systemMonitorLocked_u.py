"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorLocked
    target = SystemMonitorTarget()
    mothers = (MonitorLocked, SystemMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemMonitorStateEvent",
        "event": "system monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor locked event",
        "classDescription": "class contained all basic information/functinality of a system monitor locked event"
    }
