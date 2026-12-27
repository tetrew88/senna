"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processSerializationErrors.processSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessSerializationError
    target = ProcessTarget()
    mothers = (ClassSerializationError, ProcessError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processSerializationError",
        "event": "process serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process serialization error",
        "classDescription": "class contained all basic information/functinality of all process serialization error of the core"
    }
