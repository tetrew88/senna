"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedUnlockPersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockPersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockPersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockPersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAccessStateError",
        "event": "failed unlock person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock person access error",
        "classDescription": "class contained all basic information/functinality of a failed unlock person access error"
    }
