"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceAlreadyExists
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceOperationError,)
    defaultValues = {
        "personPreferenceAction": "create",
        "eventType": "personPreferenceOperationError",
        "event": "person preference already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person preference already exists error",
        "classDescription": "class contained all basic information/functinality of a person preference already exists error"
    }
