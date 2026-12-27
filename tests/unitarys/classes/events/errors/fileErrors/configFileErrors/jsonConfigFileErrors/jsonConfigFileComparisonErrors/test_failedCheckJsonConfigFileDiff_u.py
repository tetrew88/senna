"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.failedCheckJsonConfigFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckJsonConfigFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckJsonConfigFileDiff
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileDiff, FailedCheckConfigFileDiff, JsonConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonConfigFileComparisonError",
        "event": "failed check json config file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file diff error"
    }
