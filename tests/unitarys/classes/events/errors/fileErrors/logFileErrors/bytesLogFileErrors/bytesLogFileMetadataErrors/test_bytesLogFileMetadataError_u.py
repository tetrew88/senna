"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.bytesLogFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileMetadataError
    target = BytesLogFileTarget()
    mothers = (BytesFileMetadataError, LogFileMetadataError, BytesLogFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "bytesLogFileMetadataError",
        "event": "bytes log file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes log file metadata error",
        "classDescription": "class contained all basic information/functinality of all bytes log file metadata error of the core"
    }
