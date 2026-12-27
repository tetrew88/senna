"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.failedCheckBytesConfigFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckBytesConfigFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckBytesConfigFileEquality
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileEquality, FailedCheckConfigFileEquality, BytesConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesConfigFileComparisonError",
        "event": "failed check bytes config file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file equality error"
    }
