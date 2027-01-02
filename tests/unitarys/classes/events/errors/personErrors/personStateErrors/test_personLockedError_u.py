"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonLockedError
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personStateError",
        "event": "person locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of person locked error",
        "classDescription": "class contained all basic information/functinality of a person locked error"
    }
