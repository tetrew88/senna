"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessSerializationErrors.failedDeserializeExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedDeserializeProcess, ExternalProcessSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalProcessSerializationError",
        "event": "failed deserialize external process",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize external process error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize external process error"
    }
