"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageInactiveError
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementStorageStateError",
        "event": "element storage inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of element storage inactive error",
        "classDescription": "class contained all basic information/functinality of an element storage inactive error"
    }