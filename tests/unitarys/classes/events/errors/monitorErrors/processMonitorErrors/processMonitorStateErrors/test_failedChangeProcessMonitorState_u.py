"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedChangeProcessMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProcessMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProcessMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProcessMonitorState
    target = ProcessMonitorTarget()
    mothers = (FailedChangeMonitorState, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processMonitorStateError",
        "event": "failed change process monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change process monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change process monitor state error"
    }
