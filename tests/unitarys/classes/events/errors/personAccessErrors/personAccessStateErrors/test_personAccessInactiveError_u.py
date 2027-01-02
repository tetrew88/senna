"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessInactiveError
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAccessStateError",
        "event": "person access inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person access inactive error",
        "classDescription": "class contained all basic information/functinality of a person access inactive error"
    }
