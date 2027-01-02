"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.personPreferenceComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_personPreferenceComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PersonPreferenceComparisonError
    target = PersonPreferenceTarget()
    mothers = (ClassComparisonError, PersonPreferenceError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personPreferenceComparisonError",
        "event": "person preference comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person preference comparison error",
        "classDescription": "class contained all basic information/functinality of all person preference comparison error of the core"
    }
