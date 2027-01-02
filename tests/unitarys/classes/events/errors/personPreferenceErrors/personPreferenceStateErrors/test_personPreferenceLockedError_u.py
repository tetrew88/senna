"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceLockedError
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personPreferenceStateError",
        "event": "person preference locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of person preference locked error",
        "classDescription": "class contained all basic information/functinality of a person preference locked error"
    }
