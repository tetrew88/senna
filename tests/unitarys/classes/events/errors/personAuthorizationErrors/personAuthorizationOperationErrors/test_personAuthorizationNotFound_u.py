"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationNotFound
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationOperationError,)
    defaultValues = {
        "personAuthorizationAction": "search",
        "eventType": "personAuthorizationOperationError",
        "event": "person authorization not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of person authorization not found error",
        "classDescription": "class contained all basic information/functinality of a person authorization not found error"
    }
