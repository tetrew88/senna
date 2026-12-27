"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFileExecutability
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "fileInformationError",
        "event": "failed check file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check file executability error"
    }
