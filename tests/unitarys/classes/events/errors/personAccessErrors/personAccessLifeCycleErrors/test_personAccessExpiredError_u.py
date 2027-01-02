"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.personAccessExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessExpiredError
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleError,)
    defaultValues = {
        "eventType": "personAccessLifeCycleError",
        "event": "person access expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of person access expired error",
        "classDescription": "class contained all basic information/functinality of a person access expired error"
    }
