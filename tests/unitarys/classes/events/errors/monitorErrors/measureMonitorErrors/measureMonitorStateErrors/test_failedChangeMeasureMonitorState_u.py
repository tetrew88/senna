"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedChangeMeasureMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeMeasureMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeMeasureMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeMeasureMonitorState
    target = MeasureMonitorTarget()
    mothers = (FailedChangeMonitorState, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "measureMonitorStateError",
        "event": "failed change measure monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change measure monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change measure monitor state error"
    }