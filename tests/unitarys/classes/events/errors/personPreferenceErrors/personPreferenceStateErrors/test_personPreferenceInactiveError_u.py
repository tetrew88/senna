"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceInactiveError
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personPreferenceStateError",
        "event": "person preference inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person preference inactive error",
        "classDescription": "class contained all basic information/functinality of a person preference inactive error"
    }
