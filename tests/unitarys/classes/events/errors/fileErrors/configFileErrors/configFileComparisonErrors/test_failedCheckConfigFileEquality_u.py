"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.failedCheckConfigFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckConfigFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckConfigFileEquality
    target = ConfigFileTarget()
    mothers = (FailedCheckFileEquality, ConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "configFileComparisonError",
        "event": "failed check config file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check config file equality error"
    }
