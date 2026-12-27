"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonFileExtraData
    target = JsonFileTarget()
    mothers = (FailedUpdateFileExtraData, JsonFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "jsonFileMetadataError",
        "event": "failed update json file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update json file extra data error"
    }
