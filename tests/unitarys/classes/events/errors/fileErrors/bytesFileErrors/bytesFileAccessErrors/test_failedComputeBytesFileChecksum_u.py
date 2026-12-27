"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedComputeBytesFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeBytesFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeBytesFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeBytesFileChecksum
    target = BytesFileTarget()
    mothers = (FailedComputeFileChecksum, BytesFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "bytesFileAccessError",
        "event": "failed compute bytes file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute bytes file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute bytes file checksum error"
    }
