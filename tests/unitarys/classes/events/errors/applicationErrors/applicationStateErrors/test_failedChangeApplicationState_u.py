"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedChangeApplicationState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeApplicationState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeApplicationState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeApplicationState
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "applicationStateError",
        "event": "failed change application state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change application state error",
        "classDescription": "class contained all basic information/functinality of a failed change application state error"
    }
