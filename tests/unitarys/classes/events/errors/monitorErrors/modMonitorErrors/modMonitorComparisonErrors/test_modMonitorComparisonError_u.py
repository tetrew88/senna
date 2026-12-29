"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.modMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_modMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ModMonitorComparisonError
    target = ModMonitorTarget()
    mothers = (MonitorComparisonError, ModMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modMonitorComparisonError",
        "event": "mod monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a mod monitor comparison error"
    }
