"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesLogFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesLogFileSymlink
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileSymlink, FailedCheckLogFileSymlink, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesLogFileInformationError",
        "event": "failed check bytes log file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file symlink error"
    }
