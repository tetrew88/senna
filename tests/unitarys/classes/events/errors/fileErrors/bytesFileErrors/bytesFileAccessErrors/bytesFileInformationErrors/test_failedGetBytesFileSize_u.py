"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileSize
    target = BytesFileTarget()
    mothers = (FailedGetFileSize, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file size error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file size error"
    }
