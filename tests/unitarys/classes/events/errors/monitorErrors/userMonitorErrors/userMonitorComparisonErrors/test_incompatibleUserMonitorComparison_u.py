"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.incompatibleUserMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleUserMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleUserMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleUserMonitorComparison
    target = UserMonitorTarget()
    mothers = (IncompatibleMonitorComparison, UserMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userMonitorComparisonError",
        "event": "incompatible user monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible user monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible user monitor comparison error"
    }
