"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessUnlockedError
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAccessStateError",
        "event": "person access unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person access unlocked error",
        "classDescription": "class contained all basic information/functinality of a person access unlocked error"
    }
