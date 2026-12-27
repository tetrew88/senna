"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedSerializeOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedSerializeSystemComponent, OperatingSystemSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "operatingSystemSerializationError",
        "event": "failed serialize operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize operating system error",
        "classDescription": "class contained all basic information/functinality of a failed serialize operating system error"
    }
