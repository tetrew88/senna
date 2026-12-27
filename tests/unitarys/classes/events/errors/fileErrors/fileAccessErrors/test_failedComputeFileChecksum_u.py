"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedComputeFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeFileChecksum
    target = FileTarget()
    mothers = (FileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "fileAccessError",
        "event": "failed compute file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute file checksum error"
    }
