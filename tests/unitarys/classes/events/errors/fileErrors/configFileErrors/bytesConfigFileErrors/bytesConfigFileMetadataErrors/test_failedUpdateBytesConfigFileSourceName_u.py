"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFileSourceName
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateBytesFileSourceName, FailedUpdateConfigFileSourceName, BytesConfigFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "bytesConfigFileMetadataError",
        "event": "failed update bytes config file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file source name error"
    }
