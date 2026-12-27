"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.failedCheckFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckFileDiff
    target = FileTarget()
    mothers = (FileComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "fileComparisonError",
        "event": "failed check file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check file diff error"
    }
