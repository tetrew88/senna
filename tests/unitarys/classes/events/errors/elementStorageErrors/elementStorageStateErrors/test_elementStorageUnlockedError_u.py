"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageUnlockedError
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementStorageStateError",
        "event": "element storage unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of element storage unlocked error",
        "classDescription": "class contained all basic information/functinality of an element storage unlocked error"
    }