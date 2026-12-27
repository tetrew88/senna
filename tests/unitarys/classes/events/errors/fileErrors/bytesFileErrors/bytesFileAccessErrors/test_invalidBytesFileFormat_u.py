"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.invalidBytesFileFormat import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidBytesFileFormat_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidBytesFileFormat

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidBytesFileFormat
    target = BytesFileTarget()
    mothers = (BytesFileAccessError,)
    defaultValues = {
        "expectedFormat": "",
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesFileAccessError",
        "event": "invalid bytes file format",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid bytes file format error",
        "classDescription": "class contained all basic information/functinality of a invalid bytes file format error"
    }
