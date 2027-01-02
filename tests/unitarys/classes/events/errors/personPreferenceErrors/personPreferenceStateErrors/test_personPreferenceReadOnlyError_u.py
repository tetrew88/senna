"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceReadOnlyError
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personPreferenceStateError",
        "event": "person preference read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person preference read only error",
        "classDescription": "class contained all basic information/functinality of a person preference read only error"
    }
