"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedInitializePersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializePersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializePersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializePersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleError,)
    defaultValues = {
        "eventType": "personAccessLifeCycleError",
        "event": "failed initialize person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize person access error",
        "classDescription": "class contained all basic information/functinality of a failed initialize person access error"
    }
