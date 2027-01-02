"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceError
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceEvent, ClassError)
    defaultValues = {
        "eventType": "personPreferenceError",
        "event": "person preference error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference error",
        "classDescription": "class contained all basic information/functinality of all person preference error of the core"
    }
