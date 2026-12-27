"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFilePath
    target = BytesFileTarget()
    mothers = (FailedGetFilePath, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file path error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file path error"
    }
