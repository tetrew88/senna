"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesFileSourceName
    target = BytesFileTarget()
    mothers = (FailedUpdateFileSourceName, BytesFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "bytesFileMetadataError",
        "event": "failed update bytes file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes file source name error"
    }
