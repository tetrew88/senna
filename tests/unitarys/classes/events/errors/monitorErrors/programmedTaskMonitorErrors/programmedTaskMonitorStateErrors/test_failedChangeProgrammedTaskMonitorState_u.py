"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedChangeProgrammedTaskMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProgrammedTaskMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProgrammedTaskMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProgrammedTaskMonitorState
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedChangeMonitorState, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskMonitorStateError",
        "event": "failed change programmed task monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change programmed task monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change programmed task monitor state error"
    }
