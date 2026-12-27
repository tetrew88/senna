"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileSize
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileSize, FailedGetConfigFileSize, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file size error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file size error"
    }
