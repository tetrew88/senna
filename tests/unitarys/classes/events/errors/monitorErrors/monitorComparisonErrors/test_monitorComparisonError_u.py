"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.monitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_monitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the MonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = MonitorComparisonError
    target = MonitorTarget()
    mothers = (ClassComparisonError, MonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "monitorComparisonError",
        "event": "monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of monitor comparison error",
        "classDescription": "class contained all basic information/functinality of all monitor comparison error of the core"
    }
