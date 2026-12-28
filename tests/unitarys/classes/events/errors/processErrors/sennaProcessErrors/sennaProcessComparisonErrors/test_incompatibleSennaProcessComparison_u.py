"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.incompatibleSennaProcessComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleSennaProcessComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleSennaProcessComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleSennaProcessComparison
    target = SennaProcessTarget()
    mothers = (IncompatibleProcessComparison, SennaProcessComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaProcessComparisonError",
        "event": "incompatible senna process comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible senna process comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible senna process comparison error"
    }
