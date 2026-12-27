"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedSerializeSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeSystem
    target = SystemTarget()
    mothers = (SystemSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemSerializationError",
        "event": "failed serialize system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize system error",
        "classDescription": "class contained all basic information/functinality of a failed serialize system error"
    }
