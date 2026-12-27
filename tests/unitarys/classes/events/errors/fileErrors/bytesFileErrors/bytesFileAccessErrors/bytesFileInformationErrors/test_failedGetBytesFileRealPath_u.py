"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileRealPath
    target = BytesFileTarget()
    mothers = (FailedGetFileRealPath, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file real path error"
    }
