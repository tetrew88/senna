"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFileExtraData
    target = FileTarget()
    mothers = (FileMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "fileMetadataError",
        "event": "failed update file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update file extra data error"
    }
