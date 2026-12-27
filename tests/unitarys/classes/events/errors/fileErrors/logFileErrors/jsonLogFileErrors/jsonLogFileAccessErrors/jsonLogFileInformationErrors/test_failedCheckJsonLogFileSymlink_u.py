"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonLogFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonLogFileSymlink
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileSymlink, FailedCheckLogFileSymlink, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonLogFileInformationError",
        "event": "failed check json log file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file symlink error"
    }
