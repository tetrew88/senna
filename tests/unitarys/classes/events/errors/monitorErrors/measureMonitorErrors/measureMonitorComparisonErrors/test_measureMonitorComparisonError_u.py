"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.measureMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_measureMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = MeasureMonitorComparisonError
    target = MeasureMonitorTarget()
    mothers = (MonitorComparisonError, MeasureMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureMonitorComparisonError",
        "event": "measure monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a measure monitor comparison error"
    }