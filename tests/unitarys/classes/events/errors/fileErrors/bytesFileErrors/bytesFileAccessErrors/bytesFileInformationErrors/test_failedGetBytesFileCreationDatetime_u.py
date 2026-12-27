"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileCreationDatetime
    target = BytesFileTarget()
    mothers = (FailedGetFileCreationDatetime, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file creation datetime error"
    }
