"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.bytesConfigFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileMetadataError
    target = BytesConfigFileTarget()
    mothers = (BytesFileMetadataError, ConfigFileMetadataError, BytesConfigFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "bytesConfigFileMetadataError",
        "event": "bytes config file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes config file metadata error",
        "classDescription": "class contained all basic information/functinality of all bytes config file metadata error of the core"
    }
