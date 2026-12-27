"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.operatingSystemMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemMetadataError
    target = OperatingSystemTarget()
    mothers = (SystemComponentMetadataError, OperatingSystemError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "operatingSystemMetadataError",
        "event": "operating system metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of operating system metadata error",
        "classDescription": "class contained all basic information/functinality of an operating system metadata error"
    }
