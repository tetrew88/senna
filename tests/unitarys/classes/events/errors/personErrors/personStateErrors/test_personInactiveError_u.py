"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonInactiveError
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personStateError",
        "event": "person inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person inactive error",
        "classDescription": "class contained all basic information/functinality of a person inactive error"
    }
