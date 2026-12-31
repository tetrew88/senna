"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.protocolComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_protocolComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProtocolComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProtocolComparisonError
    target = ProtocolTarget()
    mothers = (ClassComparisonError, ProtocolError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolComparisonError",
        "event": "protocol comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol comparison error",
        "classDescription": "class contained all basic information/functinality of all protocol comparison error of the core"
    }