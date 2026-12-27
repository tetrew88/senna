"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.incompatibleSennaHostComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleSennaHostComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleSennaHostComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleSennaHostComparison
    target = SennaHostTarget()
    mothers = (IncompatibleHostComparison, SennaHostComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaHostComparisonError",
        "event": "incompatible senna host comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible senna host comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible senna host comparison error"
    }
