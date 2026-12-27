"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedChangeProcessMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProcessMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProcessMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProcessMonitorPriority
    target = ProcessMonitorTarget()
    mothers = (FailedChangeMonitorPriority, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "processMonitorStateError",
        "event": "failed change process monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change process monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change process monitor priority error"
    }
