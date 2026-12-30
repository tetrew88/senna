"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageActiveError
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementStorageStateError",
        "event": "element storage active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of element storage active error",
        "classDescription": "class contained all basic information/functinality of an element storage active error"
    }