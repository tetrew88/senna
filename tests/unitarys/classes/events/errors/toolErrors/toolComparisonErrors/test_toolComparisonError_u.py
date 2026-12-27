"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.toolComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_toolComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ToolComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ToolComparisonError
    target = ToolTarget()
    mothers = (ClassComparisonError, ToolError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "toolComparisonError",
        "event": "tool comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of tool comparison error",
        "classDescription": "class contained all basic information/functinality of all tool comparison error of the core"
    }
