"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileName
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileName, FailedGetConfigFileName, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file name error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file name error"
    }
