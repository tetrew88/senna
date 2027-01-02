"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessReadOnlyError
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAccessStateError",
        "event": "person access read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person access read only error",
        "classDescription": "class contained all basic information/functinality of a person access read only error"
    }
