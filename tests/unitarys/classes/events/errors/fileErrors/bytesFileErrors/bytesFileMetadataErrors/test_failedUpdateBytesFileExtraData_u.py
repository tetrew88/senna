"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesFileExtraData
    target = BytesFileTarget()
    mothers = (FailedUpdateFileExtraData, BytesFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "bytesFileMetadataError",
        "event": "failed update bytes file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes file extra data error"
    }
