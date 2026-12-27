"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.incompatibleJsonConfigFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleJsonConfigFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleJsonConfigFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleJsonConfigFileComparison
    target = JsonConfigFileTarget()
    mothers = (IncompatibleJsonFileComparison, IncompatibleConfigFileComparison, JsonConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonConfigFileComparisonError",
        "event": "incompatible json config file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible json config file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible json config file comparison error"
    }
