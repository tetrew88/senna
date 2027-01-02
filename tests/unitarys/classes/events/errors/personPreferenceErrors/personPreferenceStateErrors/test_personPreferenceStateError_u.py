"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceStateError
    target = PersonPreferenceTarget()
    mothers = (ClassStateError, PersonPreferenceError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personPreferenceStateError",
        "event": "person preference state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference state error",
        "classDescription": "class contained all basic information/functinality of all person preference state error of the core"
    }
