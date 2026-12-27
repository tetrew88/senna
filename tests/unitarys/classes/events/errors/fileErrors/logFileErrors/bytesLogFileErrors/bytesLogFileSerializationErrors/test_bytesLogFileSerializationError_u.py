"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileSerializationErrors.bytesLogFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileSerializationError
    target = BytesLogFileTarget()
    mothers = (BytesFileSerializationError, LogFileSerializationError, BytesLogFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesLogFileSerializationError",
        "event": "bytes log file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes log file serialization error",
        "classDescription": "class contained all basic information/functinality of all bytes log file serialization error of the core"
    }
