"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.incompatibleProcessComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleProcessComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleProcessComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleProcessComparison
    target = ProcessTarget()
    mothers = (ProcessComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processComparisonError",
        "event": "incompatible process comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible process comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible process comparison error"
    }
