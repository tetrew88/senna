"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesFileReadability
    target = BytesFileTarget()
    mothers = (FailedCheckFileReadability, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesFileInformationError",
        "event": "failed check bytes file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file readability error"
    }
