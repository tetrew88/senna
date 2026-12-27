"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.failedCheckConfigFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckConfigFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckConfigFileDiff
    target = ConfigFileTarget()
    mothers = (FailedCheckFileDiff, ConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "configFileComparisonError",
        "event": "failed check config file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check config file diff error"
    }
