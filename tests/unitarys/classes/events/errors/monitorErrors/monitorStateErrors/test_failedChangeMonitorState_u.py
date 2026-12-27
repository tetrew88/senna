"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedChangeMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeMonitorState
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "monitorStateError",
        "event": "failed change monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change monitor state error"
    }
