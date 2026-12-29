"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.incompatibleApplicationMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleApplicationMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleApplicationMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleApplicationMonitorComparison
    target = ApplicationMonitorTarget()
    mothers = (IncompatibleProcessMonitorComparison, ApplicationMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationMonitorComparisonError",
        "event": "incompatible application monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible application monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible application monitor comparison error"
    }
