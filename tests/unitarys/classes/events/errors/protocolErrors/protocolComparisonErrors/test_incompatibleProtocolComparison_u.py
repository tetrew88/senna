"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.incompatibleProtocolComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleProtocolComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleProtocolComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleProtocolComparison
    target = ProtocolTarget()
    mothers = (ProtocolComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolComparisonError",
        "event": "incompatible protocol comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible protocol comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible protocol comparison error"
    }