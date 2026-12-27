"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.incompatibleBytesConfigFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleBytesConfigFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleBytesConfigFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleBytesConfigFileComparison
    target = BytesConfigFileTarget()
    mothers = (IncompatibleBytesFileComparison, IncompatibleConfigFileComparison, BytesConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesConfigFileComparisonError",
        "event": "incompatible bytes config file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible bytes config file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible bytes config file comparison error"
    }
