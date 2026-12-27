"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.incompatibleServerClientComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleServerClientComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleServerClientComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleServerClientComparison
    target = ServerClientTarget()
    mothers = (ServerClientComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "serverClientComparisonError",
        "event": "incompatible server client comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible server client comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible server client comparison error"
    }
