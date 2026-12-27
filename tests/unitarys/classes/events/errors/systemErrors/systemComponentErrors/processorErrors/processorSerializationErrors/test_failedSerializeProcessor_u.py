"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedSerializeProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeProcessor
    target = ProcessorTarget()
    mothers = (FailedSerializeSystemComponent, ProcessorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processorSerializationError",
        "event": "failed serialize processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize processor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize processor error"
    }
