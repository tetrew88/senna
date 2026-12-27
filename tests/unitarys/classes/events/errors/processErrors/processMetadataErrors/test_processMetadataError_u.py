"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.processMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMetadataError
    target = ProcessTarget()
    mothers = (ClassMetadataError, ProcessError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "processMetadataError",
        "event": "process metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process metadata error",
        "classDescription": "class contained all basic information/functinality of all process metadata error of the core"
    }
