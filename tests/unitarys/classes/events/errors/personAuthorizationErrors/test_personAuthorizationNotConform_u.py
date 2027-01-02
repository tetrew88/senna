"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationNotConform
    target = PersonAuthorizationTarget()
    mothers = (ClassNotConform, PersonAuthorizationError)
    defaultValues = {
        "eventType": "personAuthorizationError",
        "event": "person authorization not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of person authorization not conform error",
        "classDescription": "class contained all basic information/functinality of a person authorization not conform error"
    }
