"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFilePath
    target = FileTarget()
    mothers = (FileMetadataError,)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "fileMetadataError",
        "event": "failed update file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update file path error",
        "classDescription": "class contained all basic information/functinality of a failed update file path error"
    }
