"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.processorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorMetadataError
    target = ProcessorTarget()
    mothers = (SystemComponentMetadataError, ProcessorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "processorMetadataError",
        "event": "processor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of processor metadata error",
        "classDescription": "class contained all basic information/functinality of a processor metadata error"
    }
