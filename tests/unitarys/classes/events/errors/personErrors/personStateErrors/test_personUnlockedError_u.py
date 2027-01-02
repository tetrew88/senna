"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonUnlockedError
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personStateError",
        "event": "person unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person unlocked error",
        "classDescription": "class contained all basic information/functinality of a person unlocked error"
    }
