"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedDeserializeProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeProcessor
    target = ProcessorTarget()
    mothers = (FailedDeserializeSystemComponent, ProcessorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processorSerializationError",
        "event": "failed deserialize processor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize processor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize processor error"
    }
