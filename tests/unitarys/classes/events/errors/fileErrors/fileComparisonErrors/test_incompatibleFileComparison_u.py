"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.incompatibleFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleFileComparison
    target = FileTarget()
    mothers = (FileComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "fileComparisonError",
        "event": "incompatible file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible file comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible file comparison error"
    }
