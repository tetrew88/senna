"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.systemMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_systemMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SystemMonitorComparisonError
    target = SystemMonitorTarget()
    mothers = (MonitorComparisonError, SystemMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemMonitorComparisonError",
        "event": "system monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a system monitor comparison error"
    }
