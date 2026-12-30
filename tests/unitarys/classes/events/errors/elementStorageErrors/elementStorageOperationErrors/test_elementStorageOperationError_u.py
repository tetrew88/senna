"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.elementStorageOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageOperationError
    target = ElementStorageTarget()
    mothers = (ElementStorageOperationEvent, ElementStorageError)
    defaultValues = {
        "elementStorageAction": "",
        "eventType": "elementStorageOperationError",
        "event": "element storage operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage operation error",
        "classDescription": "class contained all basic information/functinality of all element storage operation error of the core"
    }