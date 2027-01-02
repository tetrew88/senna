"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessActiveError
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAccessStateError",
        "event": "person access active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person access active error",
        "classDescription": "class contained all basic information/functinality of a person access active error"
    }
