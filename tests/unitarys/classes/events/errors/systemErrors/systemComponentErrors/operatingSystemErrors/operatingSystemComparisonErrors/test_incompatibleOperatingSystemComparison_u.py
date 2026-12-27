"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.incompatibleOperatingSystemComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleOperatingSystemComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleOperatingSystemComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleOperatingSystemComparison
    target = OperatingSystemTarget()
    mothers = (IncompatibleSystemComponentComparison, OperatingSystemComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "operatingSystemComparisonError",
        "event": "incompatible operating system comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible operating system comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible operating system comparison error"
    }
