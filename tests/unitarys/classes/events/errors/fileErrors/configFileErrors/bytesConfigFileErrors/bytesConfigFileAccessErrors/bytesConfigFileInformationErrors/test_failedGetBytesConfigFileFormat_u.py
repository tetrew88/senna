"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileFormat import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileFormat_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileFormat

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileFormat
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileFormat, FailedGetConfigFileFormat, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file format",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file format error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file format error"
    }
