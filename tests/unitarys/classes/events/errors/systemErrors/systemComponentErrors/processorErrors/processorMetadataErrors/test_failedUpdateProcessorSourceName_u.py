"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessorSourceName
    target = ProcessorTarget()
    mothers = (FailedUpdateSystemComponentSourceName, ProcessorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "processorMetadataError",
        "event": "failed update processor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update processor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update processor source name error"
    }
