"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.systemMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorOperationError
    target = SystemMonitorTarget()
    mothers = (MonitorOperationError, SystemMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "systemMonitorOperationError",
        "event": "system monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor operation error",
        "classDescription": "class contained all basic information/functinality of a system monitor operation error"
    }
