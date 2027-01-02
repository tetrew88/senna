"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.interfaceComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_interfaceComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the InterfaceComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = InterfaceComparisonError
    target = InterfaceTarget()
    mothers = (ClassComparisonError, InterfaceError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "interfaceComparisonError",
        "event": "interface comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of interface comparison error",
        "classDescription": "class contained all basic information/functinality of all interface comparison error of the core"
    }
