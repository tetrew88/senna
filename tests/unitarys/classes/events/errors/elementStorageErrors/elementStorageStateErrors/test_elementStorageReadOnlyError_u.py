"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageReadOnlyError
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementStorageStateError",
        "event": "element storage read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of element storage read only error",
        "classDescription": "class contained all basic information/functinality of an element storage read only error"
    }