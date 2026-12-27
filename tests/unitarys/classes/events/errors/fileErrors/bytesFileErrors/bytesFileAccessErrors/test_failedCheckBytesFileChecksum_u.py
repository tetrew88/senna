"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedCheckBytesFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesFileChecksum
    target = BytesFileTarget()
    mothers = (FailedCheckFileChecksum, BytesFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "bytesFileAccessError",
        "event": "failed check bytes file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file checksum error"
    }
