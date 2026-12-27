"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.failedCheckJsonFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckJsonFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckJsonFileDiff
    target = JsonFileTarget()
    mothers = (FailedCheckFileDiff, JsonFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonFileComparisonError",
        "event": "failed check json file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check json file diff error"
    }
