"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesFileExecutability
    target = BytesFileTarget()
    mothers = (FailedCheckFileExecutability, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesFileInformationError",
        "event": "failed check bytes file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file executability error"
    }
