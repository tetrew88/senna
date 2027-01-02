"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedUpdatePersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleError,)
    defaultValues = {
        "eventType": "personAccessLifeCycleError",
        "event": "failed update person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person access error",
        "classDescription": "class contained all basic information/functinality of a failed update person access error"
    }
