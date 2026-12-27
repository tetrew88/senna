"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesFilePath
    target = BytesFileTarget()
    mothers = (FailedUpdateFilePath, BytesFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "bytesFileMetadataError",
        "event": "failed update bytes file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes file path error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes file path error"
    }
