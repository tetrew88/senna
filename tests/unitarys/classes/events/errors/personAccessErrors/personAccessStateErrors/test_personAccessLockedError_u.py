"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessLockedError
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAccessStateError",
        "event": "person access locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of person access locked error",
        "classDescription": "class contained all basic information/functinality of a person access locked error"
    }
