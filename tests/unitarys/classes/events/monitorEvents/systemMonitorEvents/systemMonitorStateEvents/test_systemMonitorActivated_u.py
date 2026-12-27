"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorActivated
    target = SystemMonitorTarget()
    mothers = (MonitorActivated, SystemMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemMonitorStateEvent",
        "event": "system monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor activated event",
        "classDescription": "class contained all basic information/functinality of a system monitor activated event"
    }
