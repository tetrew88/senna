"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.incompatibleDomicileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleDomicileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleDomicileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleDomicileComparison
    target = DomicileTarget()
    mothers = (DomicileComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileComparisonError",
        "event": "incompatible domicile comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible domicile comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible domicile comparison error"
    }