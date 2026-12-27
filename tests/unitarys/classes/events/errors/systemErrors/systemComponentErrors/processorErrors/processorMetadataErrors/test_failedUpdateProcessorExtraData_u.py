"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessorExtraData
    target = ProcessorTarget()
    mothers = (FailedUpdateSystemComponentExtraData, ProcessorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "processorMetadataError",
        "event": "failed update processor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update processor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update processor extra data error"
    }
