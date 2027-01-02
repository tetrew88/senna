"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.incompatibleInterfaceComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleInterfaceComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleInterfaceComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleInterfaceComparison
    target = InterfaceTarget()
    mothers = (InterfaceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "interfaceComparisonError",
        "event": "incompatible interface comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible interface comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible interface comparison error"
    }
