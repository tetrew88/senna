"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileRealPath
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileRealPath, FailedGetConfigFileRealPath, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file real path error"
    }
