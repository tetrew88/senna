"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceUnlockedError
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personPreferenceStateError",
        "event": "person preference unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person preference unlocked error",
        "classDescription": "class contained all basic information/functinality of a person preference unlocked error"
    }
