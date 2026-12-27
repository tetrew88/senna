"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.serverClientComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_serverClientComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ServerClientComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ServerClientComparisonError
    target = ServerClientTarget()
    mothers = (ClassComparisonError, ServerClientError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "serverClientComparisonError",
        "event": "server client comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of server client comparison error",
        "classDescription": "class contained all basic information/functinality of all server client comparison error of the core"
    }
