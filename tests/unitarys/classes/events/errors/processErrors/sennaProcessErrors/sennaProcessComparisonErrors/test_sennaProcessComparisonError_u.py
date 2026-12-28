"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.sennaProcessComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_sennaProcessComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SennaProcessComparisonError
    target = SennaProcessTarget()
    mothers = (ProcessComparisonError, SennaProcessError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaProcessComparisonError",
        "event": "senna process comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna process comparison error",
        "classDescription": "class contained all basic information/functinality of all senna process comparison error of the core"
    }
