"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateOperatingSystemSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateOperatingSystemSourceName
    target = OperatingSystemTarget()
    mothers = (FailedUpdateSystemComponentSourceName, OperatingSystemMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "operatingSystemMetadataError",
        "event": "failed update operating system source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update operating system source name error",
        "classDescription": "class contained all basic information/functinality of a failed update operating system source name error"
    }
