"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesFileExistence
    target = BytesFileTarget()
    mothers = (FailedCheckFileExistence, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesFileInformationError",
        "event": "failed check bytes file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file existence error"
    }
