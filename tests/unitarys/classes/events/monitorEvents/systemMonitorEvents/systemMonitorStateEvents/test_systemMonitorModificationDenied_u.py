"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorModificationDenied
    target = SystemMonitorTarget()
    mothers = (MonitorModificationDenied, SystemMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "systemMonitorStateEvent",
        "event": "system monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of system monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a system monitor modification denied event"
    }
