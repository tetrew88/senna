"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.incompatibleBytesFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleBytesFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleBytesFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleBytesFileComparison
    target = BytesFileTarget()
    mothers = (IncompatibleFileComparison, BytesFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesFileComparisonError",
        "event": "incompatible bytes file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible bytes file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible bytes file comparison error"
    }
