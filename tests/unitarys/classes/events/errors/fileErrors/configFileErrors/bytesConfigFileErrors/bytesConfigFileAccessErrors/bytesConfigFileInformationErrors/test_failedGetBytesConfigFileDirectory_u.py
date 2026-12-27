"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileDirectory
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileDirectory, FailedGetConfigFileDirectory, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file directory error"
    }
