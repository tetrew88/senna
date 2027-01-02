"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceAttributeNotConform
    target = PersonPreferenceTarget()
    mothers = (ClassAttributeNotConform, PersonPreferenceError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "personPreferenceError",
        "event": "person preference attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of person preference attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a person preference attribute not conform error"
    }
