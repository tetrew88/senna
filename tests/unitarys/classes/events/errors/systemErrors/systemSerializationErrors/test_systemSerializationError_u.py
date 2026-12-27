"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.systemSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemSerializationError
    target = SystemTarget()
    mothers = (ClassSerializationError, SystemError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemSerializationError",
        "event": "system serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system serialization error",
        "classDescription": "class contained all basic information/functinality of all system serialization error of the core"
    }
