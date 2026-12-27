"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileDirectory
    target = BytesFileTarget()
    mothers = (FailedGetFileDirectory, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file directory error"
    }
