"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonActiveError
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personStateError",
        "event": "person active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person active error",
        "classDescription": "class contained all basic information/functinality of a person active error"
    }
