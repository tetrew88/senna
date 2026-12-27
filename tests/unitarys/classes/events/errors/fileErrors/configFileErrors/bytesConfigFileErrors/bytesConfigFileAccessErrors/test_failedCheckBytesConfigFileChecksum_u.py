"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.failedCheckBytesConfigFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileChecksum
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileChecksum, FailedCheckConfigFileChecksum, BytesConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "bytesConfigFileAccessError",
        "event": "failed check bytes config file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file checksum error"
    }
