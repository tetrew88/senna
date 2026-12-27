"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processSerializationErrors.failedDeserializeProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeProcess
    target = ProcessTarget()
    mothers = (ProcessSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processSerializationError",
        "event": "failed deserialize process",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize process error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize process error"
    }
