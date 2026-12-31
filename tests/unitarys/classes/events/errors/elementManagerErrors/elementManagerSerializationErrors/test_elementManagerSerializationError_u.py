"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerSerializationErrors.elementManagerSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerSerializationError
    target = ElementManagerTarget()
    mothers = (ClassSerializationError, ElementManagerError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementManagerSerializationError",
        "event": "element manager serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element manager serialization error",
        "classDescription": "class contained all basic information/functinality of all element manager serialization error of the core"
    }