"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedActivatePersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivatePersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivatePersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivatePersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAccessStateError",
        "event": "failed activate person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate person access error",
        "classDescription": "class contained all basic information/functinality of a failed activate person access error"
    }
