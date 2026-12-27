"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.configFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileMetadataError
    target = ConfigFileTarget()
    mothers = (FileMetadataError, ConfigFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "configFileMetadataError",
        "event": "config file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of config file metadata error",
        "classDescription": "class contained all basic information/functinality of all config file metadata error of the core"
    }
