"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckOperatingSystemDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckOperatingSystemDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckOperatingSystemDiff
    target = OperatingSystemTarget()
    mothers = (FailedCheckSystemComponentDiff, OperatingSystemComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "operatingSystemComparisonError",
        "event": "failed check operating system diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check operating system diff error",
        "classDescription": "class contained all basic information/functinality of a failed check operating system diff error"
    }
