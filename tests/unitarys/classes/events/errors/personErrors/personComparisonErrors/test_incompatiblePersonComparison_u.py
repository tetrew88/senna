"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.incompatiblePersonComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatiblePersonComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatiblePersonComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatiblePersonComparison
    target = PersonTarget()
    mothers = (PersonComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personComparisonError",
        "event": "incompatible person comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible person comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible person comparison error"
    }
