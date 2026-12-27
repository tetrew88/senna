"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedUpdateProcessorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessorTags
    target = ProcessorTarget()
    mothers = (FailedUpdateSystemComponentTags, ProcessorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "processorTagsError",
        "event": "failed update processor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update processor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update processor tags error"
    }
