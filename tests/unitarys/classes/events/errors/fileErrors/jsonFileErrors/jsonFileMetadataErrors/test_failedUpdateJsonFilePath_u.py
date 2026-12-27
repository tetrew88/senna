"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonFilePath
    target = JsonFileTarget()
    mothers = (FailedUpdateFilePath, JsonFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "jsonFileMetadataError",
        "event": "failed update json file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json file path error",
        "classDescription": "class contained all basic information/functinality of a failed update json file path error"
    }
