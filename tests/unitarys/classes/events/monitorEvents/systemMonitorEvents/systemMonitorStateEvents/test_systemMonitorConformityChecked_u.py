"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorConformityChecked
    target = SystemMonitorTarget()
    mothers = (MonitorConformityChecked, SystemMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemMonitorStateEvent",
        "event": "system monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a system monitor conformity checked event"
    }
