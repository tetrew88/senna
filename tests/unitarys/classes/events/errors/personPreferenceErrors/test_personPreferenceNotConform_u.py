"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceNotConform
    target = PersonPreferenceTarget()
    mothers = (ClassNotConform, PersonPreferenceError)
    defaultValues = {
        "eventType": "personPreferenceError",
        "event": "person preference not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of person preference not conform error",
        "classDescription": "class contained all basic information/functinality of a person preference not conform error"
    }
