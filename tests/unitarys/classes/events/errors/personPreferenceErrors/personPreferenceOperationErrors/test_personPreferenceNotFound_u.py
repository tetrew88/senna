"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceNotFound
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceOperationError,)
    defaultValues = {
        "personPreferenceAction": "search",
        "eventType": "personPreferenceOperationError",
        "event": "person preference not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of person preference not found error",
        "classDescription": "class contained all basic information/functinality of a person preference not found error"
    }
