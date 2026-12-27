"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.failedComputeBytesConfigFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeBytesConfigFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeBytesConfigFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeBytesConfigFileChecksum
    target = BytesConfigFileTarget()
    mothers = (FailedComputeBytesFileChecksum, FailedComputeConfigFileChecksum, BytesConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "bytesConfigFileAccessError",
        "event": "failed compute bytes config file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute bytes config file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute bytes config file checksum error"
    }
