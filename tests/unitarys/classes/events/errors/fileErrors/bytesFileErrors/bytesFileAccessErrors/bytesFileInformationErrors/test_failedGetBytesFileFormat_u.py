"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileFormat import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileFormat_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileFormat

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileFormat
    target = BytesFileTarget()
    mothers = (BytesFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file format",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file format error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file format error"
    }
