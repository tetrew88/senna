"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileSymlink
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileSymlink, FailedCheckConfigFileSymlink, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed check bytes config file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file symlink error"
    }
