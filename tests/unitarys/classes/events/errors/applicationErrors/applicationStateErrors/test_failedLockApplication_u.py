"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedLockApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockApplication
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationStateError",
        "event": "failed lock application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock application error",
        "classDescription": "class contained all basic information/functinality of a failed lock application error"
    }
