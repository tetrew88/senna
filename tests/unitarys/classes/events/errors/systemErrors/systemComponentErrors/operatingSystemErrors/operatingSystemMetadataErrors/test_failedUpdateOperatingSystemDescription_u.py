"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateOperatingSystemDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateOperatingSystemDescription
    target = OperatingSystemTarget()
    mothers = (FailedUpdateSystemComponentDescription, OperatingSystemMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "operatingSystemMetadataError",
        "event": "failed update operating system description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update operating system description error",
        "classDescription": "class contained all basic information/functinality of a failed update operating system description error"
    }
