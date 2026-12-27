"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.failedCheckJsonConfigFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckJsonConfigFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckJsonConfigFileEquality
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileEquality, FailedCheckConfigFileEquality, JsonConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonConfigFileComparisonError",
        "event": "failed check json config file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file equality error"
    }
