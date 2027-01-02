"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.failedCheckInterfaceEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckInterfaceEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckInterfaceEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckInterfaceEquality
    target = InterfaceTarget()
    mothers = (InterfaceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "interfaceComparisonError",
        "event": "failed check interface equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check interface equality error",
        "classDescription": "class contained all basic information/functinality of a failed check interface equality error"
    }
