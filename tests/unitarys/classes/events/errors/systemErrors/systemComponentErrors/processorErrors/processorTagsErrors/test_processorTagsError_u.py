"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.processorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorTagsError
    target = ProcessorTarget()
    mothers = (SystemComponentTagsError, ProcessorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "processorTagsError",
        "event": "processor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of processor tags error",
        "classDescription": "class contained all basic information/functinality of a processor tags error"
    }
