"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferencePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferencePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferencePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferencePriorityError
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "personPreferenceStateError",
        "event": "person preference priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person preference priority error",
        "classDescription": "class contained all basic information/functinality of a person preference priority error"
    }
