"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileBaseName
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileBaseName, FailedGetConfigFileBaseName, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file base name error"
    }
