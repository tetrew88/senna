"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedActivateSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedActivateMonitor, SystemMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemMonitorStateError",
        "event": "failed activate system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate system monitor error"
    }
