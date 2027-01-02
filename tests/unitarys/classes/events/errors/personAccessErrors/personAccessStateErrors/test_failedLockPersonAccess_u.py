"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedLockPersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockPersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockPersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockPersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAccessStateError",
        "event": "failed lock person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock person access error",
        "classDescription": "class contained all basic information/functinality of a failed lock person access error"
    }
