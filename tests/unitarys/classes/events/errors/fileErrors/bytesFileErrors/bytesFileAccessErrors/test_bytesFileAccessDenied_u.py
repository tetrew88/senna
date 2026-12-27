"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileAccessDenied
    target = BytesFileTarget()
    mothers = (FileAccessDenied, BytesFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesFileAccessError",
        "event": "bytes file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of bytes file access denied error",
        "classDescription": "class contained all basic information/functinality of a bytes file access denied error"
    }
