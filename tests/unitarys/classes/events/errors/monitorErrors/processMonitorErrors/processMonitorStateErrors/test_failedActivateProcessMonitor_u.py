"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedActivateProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedActivateMonitor, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "processMonitorStateError",
        "event": "failed activate process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate process monitor error"
    }
