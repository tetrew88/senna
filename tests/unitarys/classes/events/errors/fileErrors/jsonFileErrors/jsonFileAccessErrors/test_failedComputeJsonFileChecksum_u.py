"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedComputeJsonFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeJsonFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeJsonFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeJsonFileChecksum
    target = JsonFileTarget()
    mothers = (FailedComputeFileChecksum, JsonFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "jsonFileAccessError",
        "event": "failed compute json file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute json file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute json file checksum error"
    }
