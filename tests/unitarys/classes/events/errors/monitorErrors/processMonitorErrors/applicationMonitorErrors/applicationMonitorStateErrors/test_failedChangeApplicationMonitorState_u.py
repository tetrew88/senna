"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedChangeApplicationMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeApplicationMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeApplicationMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeApplicationMonitorState
    target = ApplicationMonitorTarget()
    mothers = (FailedChangeProcessMonitorState, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "applicationMonitorStateError",
        "event": "failed change application monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change application monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change application monitor state error"
    }
