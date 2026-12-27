"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processSerializationErrors.failedSerializeProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeProcess
    target = ProcessTarget()
    mothers = (ProcessSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processSerializationError",
        "event": "failed serialize process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize process error",
        "classDescription": "class contained all basic information/functinality of a failed serialize process error"
    }
