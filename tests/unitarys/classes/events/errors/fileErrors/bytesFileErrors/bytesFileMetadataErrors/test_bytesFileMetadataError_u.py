"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.bytesFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileMetadataError
    target = BytesFileTarget()
    mothers = (FileMetadataError, BytesFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "bytesFileMetadataError",
        "event": "bytes file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes file metadata error",
        "classDescription": "class contained all basic information/functinality of all bytes file metadata error of the core"
    }
