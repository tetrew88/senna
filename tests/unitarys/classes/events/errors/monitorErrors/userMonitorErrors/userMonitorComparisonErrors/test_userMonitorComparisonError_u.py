"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.userMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_userMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = UserMonitorComparisonError
    target = UserMonitorTarget()
    mothers = (MonitorComparisonError, UserMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userMonitorComparisonError",
        "event": "user monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a user monitor comparison error"
    }
