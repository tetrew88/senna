"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.failedCheckInterfaceDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckInterfaceDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckInterfaceDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckInterfaceDiff
    target = InterfaceTarget()
    mothers = (InterfaceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "interfaceComparisonError",
        "event": "failed check interface diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check interface diff error",
        "classDescription": "class contained all basic information/functinality of a failed check interface diff error"
    }
