"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.incompatiblePersonPreferenceComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatiblePersonPreferenceComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatiblePersonPreferenceComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatiblePersonPreferenceComparison
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personPreferenceComparisonError",
        "event": "incompatible person preference comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible person preference comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible person preference comparison error"
    }
