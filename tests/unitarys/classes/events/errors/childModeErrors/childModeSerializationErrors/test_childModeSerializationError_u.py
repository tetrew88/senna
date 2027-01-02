"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeSerializationErrors.childModeSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeSerializationError
    target = ChildModeTarget()
    mothers = (ClassSerializationError, ChildModeError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "childModeSerializationError",
        "event": "child mode serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of child mode serialization error",
        "classDescription": "class contained all basic information/functinality of all child mode serialization error of the core"
    }
