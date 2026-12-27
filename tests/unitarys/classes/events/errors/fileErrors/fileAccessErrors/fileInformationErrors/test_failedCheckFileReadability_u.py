"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFileReadability
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "fileInformationError",
        "event": "failed check file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check file readability error"
    }
