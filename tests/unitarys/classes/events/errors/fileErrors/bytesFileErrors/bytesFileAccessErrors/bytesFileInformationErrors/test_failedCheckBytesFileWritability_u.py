"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesFileWritability
    target = BytesFileTarget()
    mothers = (FailedCheckFileWritability, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesFileInformationError",
        "event": "failed check bytes file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file writability error"
    }
