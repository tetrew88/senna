"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.personAuthorizationExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationExpiredError
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleError,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleError",
        "event": "person authorization expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of person authorization expired error",
        "classDescription": "class contained all basic information/functinality of a person authorization expired error"
    }
