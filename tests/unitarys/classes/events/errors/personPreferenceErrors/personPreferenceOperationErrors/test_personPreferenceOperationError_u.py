"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceOperationError
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceOperationEvent, PersonPreferenceError)
    defaultValues = {
        "personPreferenceAction": "",
        "eventType": "personPreferenceOperationError",
        "event": "person preference operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference operation error",
        "classDescription": "class contained all basic information/functinality of all person preference operation error of the core"
    }
