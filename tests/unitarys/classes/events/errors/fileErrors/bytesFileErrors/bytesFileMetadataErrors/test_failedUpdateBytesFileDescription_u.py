"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesFileDescription
    target = BytesFileTarget()
    mothers = (FailedUpdateFileDescription, BytesFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "bytesFileMetadataError",
        "event": "failed update bytes file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes file description error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes file description error"
    }
