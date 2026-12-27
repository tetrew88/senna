"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorPriorityError
    target = ProcessMonitorTarget()
    mothers = (MonitorPriorityError, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "processMonitorStateError",
        "event": "process monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of process monitor priority error",
        "classDescription": "class contained all basic information/functinality of a process monitor priority error"
    }
