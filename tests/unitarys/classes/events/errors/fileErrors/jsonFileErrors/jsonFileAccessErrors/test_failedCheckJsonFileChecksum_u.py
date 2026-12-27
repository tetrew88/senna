"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedCheckJsonFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonFileChecksum
    target = JsonFileTarget()
    mothers = (FailedCheckFileChecksum, JsonFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "jsonFileAccessError",
        "event": "failed check json file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check json file checksum error"
    }
