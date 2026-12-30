"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.incompatibleElementStorageComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleElementStorageComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleElementStorageComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleElementStorageComparison
    target = ElementStorageTarget()
    mothers = (ElementStorageComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementStorageComparisonError",
        "event": "incompatible element storage comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible element storage comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible element storage comparison error"
    }