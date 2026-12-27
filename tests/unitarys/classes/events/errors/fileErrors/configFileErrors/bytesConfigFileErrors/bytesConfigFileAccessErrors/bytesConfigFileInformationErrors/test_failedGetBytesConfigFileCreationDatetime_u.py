"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileCreationDatetime
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileCreationDatetime, FailedGetConfigFileCreationDatetime, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file creation datetime error"
    }
