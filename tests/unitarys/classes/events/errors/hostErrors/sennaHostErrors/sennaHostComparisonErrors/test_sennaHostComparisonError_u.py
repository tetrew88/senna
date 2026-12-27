"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.sennaHostComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_sennaHostComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SennaHostComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SennaHostComparisonError
    target = SennaHostTarget()
    mothers = (HostComparisonError, SennaHostError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaHostComparisonError",
        "event": "senna host comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna host comparison error",
        "classDescription": "class contained all basic information/functinality of all senna host comparison error of the core"
    }
