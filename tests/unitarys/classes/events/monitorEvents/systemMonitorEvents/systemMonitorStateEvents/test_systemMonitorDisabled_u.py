"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorDisabled
    target = SystemMonitorTarget()
    mothers = (MonitorDisabled, SystemMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemMonitorStateEvent",
        "event": "system monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a system monitor disabled event"
    }
