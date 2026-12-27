"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.processMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_processMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProcessMonitorComparisonError
    target = ProcessMonitorTarget()
    mothers = (MonitorComparisonError, ProcessMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processMonitorComparisonError",
        "event": "process monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a process monitor comparison error"
    }
