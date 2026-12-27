"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFileExtraData
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateJsonFileExtraData, FailedUpdateConfigFileExtraData, JsonConfigFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "jsonConfigFileMetadataError",
        "event": "failed update json config file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file extra data error"
    }
