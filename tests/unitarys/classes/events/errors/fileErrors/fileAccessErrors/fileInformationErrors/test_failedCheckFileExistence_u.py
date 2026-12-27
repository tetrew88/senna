"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFileExistence
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "fileInformationError",
        "event": "failed check file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check file existence error"
    }
