"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.failedCheckToolDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckToolDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckToolDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckToolDiff
    target = ToolTarget()
    mothers = (ToolComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "toolComparisonError",
        "event": "failed check tool diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check tool diff error",
        "classDescription": "class contained all basic information/functinality of a failed check tool diff error"
    }
