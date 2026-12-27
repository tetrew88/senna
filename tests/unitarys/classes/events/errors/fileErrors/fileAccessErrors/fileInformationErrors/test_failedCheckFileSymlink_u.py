"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFileSymlink
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "fileInformationError",
        "event": "failed check file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check file symlink error"
    }
