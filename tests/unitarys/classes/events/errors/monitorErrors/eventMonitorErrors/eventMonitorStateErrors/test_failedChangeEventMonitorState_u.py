"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedChangeEventMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeEventMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeEventMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeEventMonitorState
    target = EventMonitorTarget()
    mothers = (FailedChangeMonitorState, EventMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "eventMonitorStateError",
        "event": "failed change event monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change event monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change event monitor state error"
    }
