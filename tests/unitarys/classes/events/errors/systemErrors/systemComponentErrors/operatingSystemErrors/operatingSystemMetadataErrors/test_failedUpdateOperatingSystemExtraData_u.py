"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateOperatingSystemExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateOperatingSystemExtraData
    target = OperatingSystemTarget()
    mothers = (FailedUpdateSystemComponentExtraData, OperatingSystemMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "operatingSystemMetadataError",
        "event": "failed update operating system extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update operating system extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update operating system extra data error"
    }
