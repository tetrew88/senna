"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.failedReadBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedReadBytesFile, FailedReadConfigFile, BytesConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesConfigFileAccessError",
        "event": "failed read bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed read bytes config file error"
    }
