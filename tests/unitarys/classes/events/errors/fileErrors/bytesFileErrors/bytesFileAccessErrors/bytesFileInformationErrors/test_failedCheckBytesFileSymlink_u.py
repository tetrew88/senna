"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesFileSymlink
    target = BytesFileTarget()
    mothers = (FailedCheckFileSymlink, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesFileInformationError",
        "event": "failed check bytes file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file symlink error"
    }
