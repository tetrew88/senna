"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.domicileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_domicileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the DomicileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = DomicileComparisonError
    target = DomicileTarget()
    mothers = (ClassComparisonError, DomicileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileComparisonError",
        "event": "domicile comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile comparison error",
        "classDescription": "class contained all basic information/functinality of all domicile comparison error of the core"
    }