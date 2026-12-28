"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.modComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_modComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ModComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ModComparisonError
    target = ModTarget()
    mothers = (ClassComparisonError, ModError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modComparisonError",
        "event": "mod comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod comparison error",
        "classDescription": "class contained all basic information/functinality of all mod comparison error of the core"
    }
