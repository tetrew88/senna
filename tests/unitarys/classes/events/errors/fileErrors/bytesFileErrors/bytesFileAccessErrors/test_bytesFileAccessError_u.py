"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileAccessError
    target = BytesFileTarget()
    mothers = (FileAccessError, BytesFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesFileAccessError",
        "event": "bytes file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bytes file access error",
        "classDescription": "class contained all basic information/functinality of all bytes file access error of the core"
    }
