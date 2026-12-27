"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.processorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorSerializationError
    target = ProcessorTarget()
    mothers = (SystemComponentSerializationError, ProcessorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processorSerializationError",
        "event": "processor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of processor serialization error",
        "classDescription": "class contained all basic information/functinality of a processor serialization error"
    }
