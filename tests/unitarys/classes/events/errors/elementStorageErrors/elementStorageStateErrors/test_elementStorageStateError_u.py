"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageStateError
    target = ElementStorageTarget()
    mothers = (ClassStateError, ElementStorageError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "elementStorageStateError",
        "event": "element storage state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage state error",
        "classDescription": "class contained all basic information/functinality of all element storage state error of the core"
    }