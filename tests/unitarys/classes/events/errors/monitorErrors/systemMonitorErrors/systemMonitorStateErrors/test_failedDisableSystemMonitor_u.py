"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedDisableSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedDisableMonitor, SystemMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemMonitorStateError",
        "event": "failed disable system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable system monitor error"
    }
