"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFileWritability
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "fileInformationError",
        "event": "failed check file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check file writability error"
    }
