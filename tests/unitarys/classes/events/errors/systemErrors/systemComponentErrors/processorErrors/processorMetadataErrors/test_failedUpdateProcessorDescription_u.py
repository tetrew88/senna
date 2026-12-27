"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessorDescription
    target = ProcessorTarget()
    mothers = (FailedUpdateSystemComponentDescription, ProcessorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "processorMetadataError",
        "event": "failed update processor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update processor description error",
        "classDescription": "class contained all basic information/functinality of a failed update processor description error"
    }
