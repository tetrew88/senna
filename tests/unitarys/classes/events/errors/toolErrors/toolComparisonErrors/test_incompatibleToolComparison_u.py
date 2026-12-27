"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.incompatibleToolComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleToolComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleToolComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleToolComparison
    target = ToolTarget()
    mothers = (ToolComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "toolComparisonError",
        "event": "incompatible tool comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible tool comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible tool comparison error"
    }
