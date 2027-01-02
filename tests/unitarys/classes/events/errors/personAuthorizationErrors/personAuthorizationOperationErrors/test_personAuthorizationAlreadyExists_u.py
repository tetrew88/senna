"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationAlreadyExists
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationOperationError,)
    defaultValues = {
        "personAuthorizationAction": "create",
        "eventType": "personAuthorizationOperationError",
        "event": "person authorization already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person authorization already exists error",
        "classDescription": "class contained all basic information/functinality of a person authorization already exists error"
    }
