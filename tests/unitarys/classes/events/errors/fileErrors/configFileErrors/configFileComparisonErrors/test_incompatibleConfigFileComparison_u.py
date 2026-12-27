"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.incompatibleConfigFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleConfigFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleConfigFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleConfigFileComparison
    target = ConfigFileTarget()
    mothers = (IncompatibleFileComparison, ConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "configFileComparisonError",
        "event": "incompatible config file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible config file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible config file comparison error"
    }
