"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.processMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorExpiredError
    target = ProcessMonitorTarget()
    mothers = (MonitorExpiredError, ProcessMonitorLifeCycleError)
    defaultValues = {
        "eventType": "processMonitorLifeCycleError",
        "event": "process monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of process monitor expired error",
        "classDescription": "class contained all basic information/functinality of a process monitor expired error"
    }
