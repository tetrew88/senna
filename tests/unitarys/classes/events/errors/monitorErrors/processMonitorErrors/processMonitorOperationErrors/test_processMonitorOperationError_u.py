"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.processMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorOperationError
    target = ProcessMonitorTarget()
    mothers = (MonitorOperationError, ProcessMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "processMonitorOperationError",
        "event": "process monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor operation error",
        "classDescription": "class contained all basic information/functinality of a process monitor operation error"
    }
