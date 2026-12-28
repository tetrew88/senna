"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedUnlockApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockApplication
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationStateError",
        "event": "failed unlock application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock application error",
        "classDescription": "class contained all basic information/functinality of a failed unlock application error"
    }
