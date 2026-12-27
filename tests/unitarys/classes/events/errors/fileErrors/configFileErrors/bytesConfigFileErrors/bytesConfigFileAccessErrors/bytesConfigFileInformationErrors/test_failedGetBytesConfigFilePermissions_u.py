"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFilePermissions
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFilePermissions, FailedGetConfigFilePermissions, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file permissions error"
    }
