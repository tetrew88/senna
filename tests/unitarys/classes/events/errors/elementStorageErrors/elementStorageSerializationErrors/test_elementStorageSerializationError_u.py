"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageSerializationErrors.elementStorageSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageSerializationError
    target = ElementStorageTarget()
    mothers = (ClassSerializationError, ElementStorageError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementStorageSerializationError",
        "event": "element storage serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element storage serialization error",
        "classDescription": "class contained all basic information/functinality of all element storage serialization error of the core"
    }