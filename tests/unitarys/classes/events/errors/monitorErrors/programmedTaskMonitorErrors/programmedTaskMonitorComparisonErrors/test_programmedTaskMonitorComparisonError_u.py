"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.programmedTaskMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProgrammedTaskMonitorComparisonError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorComparisonError, ProgrammedTaskMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskMonitorComparisonError",
        "event": "programmed task monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor comparison error"
    }
