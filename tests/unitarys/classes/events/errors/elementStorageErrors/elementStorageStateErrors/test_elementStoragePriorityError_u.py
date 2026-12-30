"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStoragePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStoragePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStoragePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStoragePriorityError
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "elementStorageStateError",
        "event": "element storage priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of element storage priority error",
        "classDescription": "class contained all basic information/functinality of an element storage priority error"
    }