"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.jsonConfigFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileMetadataError
    target = JsonConfigFileTarget()
    mothers = (JsonFileMetadataError, ConfigFileMetadataError, JsonConfigFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "jsonConfigFileMetadataError",
        "event": "json config file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json config file metadata error",
        "classDescription": "class contained all basic information/functinality of all json config file metadata error of the core"
    }
