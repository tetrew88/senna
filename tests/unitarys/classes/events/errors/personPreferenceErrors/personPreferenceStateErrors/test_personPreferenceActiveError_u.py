"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceActiveError
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personPreferenceStateError",
        "event": "person preference active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person preference active error",
        "classDescription": "class contained all basic information/functinality of a person preference active error"
    }
