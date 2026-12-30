"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageLockedError
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementStorageStateError",
        "event": "element storage locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of element storage locked error",
        "classDescription": "class contained all basic information/functinality of an element storage locked error"
    }