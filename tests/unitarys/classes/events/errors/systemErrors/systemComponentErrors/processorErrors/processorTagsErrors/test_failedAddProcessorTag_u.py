"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedAddProcessorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddProcessorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddProcessorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddProcessorTag
    target = ProcessorTarget()
    mothers = (FailedAddSystemComponentTag, ProcessorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "processorTagsError",
        "event": "failed add processor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add processor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add processor tag error"
    }
