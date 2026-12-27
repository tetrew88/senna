"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedCheckFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFileChecksum
    target = FileTarget()
    mothers = (FileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "fileAccessError",
        "event": "failed check file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check file checksum error"
    }
