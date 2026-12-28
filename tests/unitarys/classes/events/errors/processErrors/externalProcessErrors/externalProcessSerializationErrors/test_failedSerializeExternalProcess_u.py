"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessSerializationErrors.failedSerializeExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedSerializeProcess, ExternalProcessSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalProcessSerializationError",
        "event": "failed serialize external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize external process error",
        "classDescription": "class contained all basic information/functinality of a failed serialize external process error"
    }
