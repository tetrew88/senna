"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFileIdentity
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateBytesFileIdentity, FailedUpdateConfigFileIdentity, BytesConfigFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "bytesConfigFileMetadataError",
        "event": "failed update bytes config file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file identity error"
    }
