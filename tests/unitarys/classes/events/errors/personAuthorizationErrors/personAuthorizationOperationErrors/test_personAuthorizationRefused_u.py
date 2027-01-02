"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationRefused import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationRefused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationRefused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationRefused
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationOperationError,)
    defaultValues = {
        "refusedPersonAuthorizationInformation": "",
        "refusedPersonName": "",
        "personAuthorizationAction": "check",
        "eventType": "personAuthorizationOperationError",
        "event": "person authorization refused",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person authorization refused error",
        "classDescription": "class contained all basic information/functinality of a person authorization refused error"
    }
