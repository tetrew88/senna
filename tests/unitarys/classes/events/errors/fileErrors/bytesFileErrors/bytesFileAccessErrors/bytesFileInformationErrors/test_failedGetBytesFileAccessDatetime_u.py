"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileAccessDatetime
    target = BytesFileTarget()
    mothers = (FailedGetFileAccessDatetime, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file access datetime error"
    }
