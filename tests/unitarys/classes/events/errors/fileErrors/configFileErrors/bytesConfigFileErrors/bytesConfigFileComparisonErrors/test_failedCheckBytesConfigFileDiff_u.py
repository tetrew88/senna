"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.failedCheckBytesConfigFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckBytesConfigFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckBytesConfigFileDiff
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileDiff, FailedCheckConfigFileDiff, BytesConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesConfigFileComparisonError",
        "event": "failed check bytes config file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file diff error"
    }
