"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFileDescription
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateBytesFileDescription, FailedUpdateConfigFileDescription, BytesConfigFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "bytesConfigFileMetadataError",
        "event": "failed update bytes config file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file description error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file description error"
    }
