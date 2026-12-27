"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.failedSerializeBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeBytesFile
    target = BytesFileTarget()
    mothers = (FailedSerializeFile, BytesFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesFileSerializationError",
        "event": "failed serialize bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize bytes file error"
    }
