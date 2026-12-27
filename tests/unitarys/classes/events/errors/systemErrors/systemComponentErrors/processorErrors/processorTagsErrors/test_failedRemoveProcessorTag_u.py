"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedRemoveProcessorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveProcessorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveProcessorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveProcessorTag
    target = ProcessorTarget()
    mothers = (FailedRemoveSystemComponentTag, ProcessorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "processorTagsError",
        "event": "failed remove processor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove processor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove processor tag error"
    }
