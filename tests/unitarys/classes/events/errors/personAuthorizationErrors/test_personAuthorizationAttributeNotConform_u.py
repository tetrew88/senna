"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationAttributeNotConform
    target = PersonAuthorizationTarget()
    mothers = (ClassAttributeNotConform, PersonAuthorizationError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "personAuthorizationError",
        "event": "person authorization attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of person authorization attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a person authorization attribute not conform error"
    }
