"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.bytesFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileSerializationError
    target = BytesFileTarget()
    mothers = (FileSerializationError, BytesFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesFileSerializationError",
        "event": "bytes file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes file serialization error",
        "classDescription": "class contained all basic information/functinality of all bytes file serialization error of the core"
    }
