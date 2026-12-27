"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileAccessDatetime
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileAccessDatetime, FailedGetConfigFileAccessDatetime, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file access datetime error"
    }
