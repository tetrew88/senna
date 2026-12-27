"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.failedDeserializeBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeBytesFile
    target = BytesFileTarget()
    mothers = (FailedDeserializeFile, BytesFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesFileSerializationError",
        "event": "failed deserialize bytes file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize bytes file error"
    }
