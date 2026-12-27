"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessorIdentity
    target = ProcessorTarget()
    mothers = (FailedUpdateSystemComponentIdentity, ProcessorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "processorMetadataError",
        "event": "failed update processor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update processor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update processor identity error"
    }
