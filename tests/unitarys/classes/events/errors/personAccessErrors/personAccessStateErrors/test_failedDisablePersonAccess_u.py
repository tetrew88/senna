"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedDisablePersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisablePersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisablePersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisablePersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAccessStateError",
        "event": "failed disable person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable person access error",
        "classDescription": "class contained all basic information/functinality of a failed disable person access error"
    }
