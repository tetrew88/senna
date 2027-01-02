"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedCreatePersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreatePersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreatePersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreatePersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleError,)
    defaultValues = {
        "eventType": "personAccessLifeCycleError",
        "event": "failed create person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create person access error",
        "classDescription": "class contained all basic information/functinality of a failed create person access error"
    }
