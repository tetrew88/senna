"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.operatingSystemSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemSerializationError
    target = OperatingSystemTarget()
    mothers = (SystemComponentSerializationError, OperatingSystemError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "operatingSystemSerializationError",
        "event": "operating system serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of operating system serialization error",
        "classDescription": "class contained all basic information/functinality of an operating system serialization error"
    }
