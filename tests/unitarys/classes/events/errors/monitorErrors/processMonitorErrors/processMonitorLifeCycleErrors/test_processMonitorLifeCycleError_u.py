"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.processMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorLifeCycleError
    target = ProcessMonitorTarget()
    mothers = (MonitorLifeCycleError, ProcessMonitorError)
    defaultValues = {
        "eventType": "processMonitorLifeCycleError",
        "event": "process monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a process monitor life cycle error"
    }
