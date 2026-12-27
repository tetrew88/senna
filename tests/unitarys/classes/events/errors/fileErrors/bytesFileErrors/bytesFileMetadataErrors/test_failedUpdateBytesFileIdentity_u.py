"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesFileIdentity
    target = BytesFileTarget()
    mothers = (FailedUpdateFileIdentity, BytesFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "bytesFileMetadataError",
        "event": "failed update bytes file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes file identity error"
    }
