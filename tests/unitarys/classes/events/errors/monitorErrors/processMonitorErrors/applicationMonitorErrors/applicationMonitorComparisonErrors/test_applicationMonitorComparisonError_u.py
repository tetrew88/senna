"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.applicationMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_applicationMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ApplicationMonitorComparisonError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorComparisonError, ApplicationMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationMonitorComparisonError",
        "event": "application monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an application monitor comparison error"
    }
