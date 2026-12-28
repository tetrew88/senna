"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessSerializationErrors.failedSerializeSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedSerializeProcess, SennaProcessSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaProcessSerializationError",
        "event": "failed serialize senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize senna process error",
        "classDescription": "class contained all basic information/functinality of a failed serialize senna process error"
    }
