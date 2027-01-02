"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationOperationError
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationOperationEvent, PersonAuthorizationError)
    defaultValues = {
        "personAuthorizationAction": "",
        "eventType": "personAuthorizationOperationError",
        "event": "person authorization operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization operation error",
        "classDescription": "class contained all basic information/functinality of all person authorization operation error of the core"
    }
