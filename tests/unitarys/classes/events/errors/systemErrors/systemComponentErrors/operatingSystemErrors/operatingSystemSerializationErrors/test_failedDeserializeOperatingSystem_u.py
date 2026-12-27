"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedDeserializeOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedDeserializeSystemComponent, OperatingSystemSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "operatingSystemSerializationError",
        "event": "failed deserialize operating system",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize operating system error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize operating system error"
    }
