"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.incompatibleProcessMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleProcessMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleProcessMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleProcessMonitorComparison
    target = ProcessMonitorTarget()
    mothers = (IncompatibleMonitorComparison, ProcessMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processMonitorComparisonError",
        "event": "incompatible process monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible process monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible process monitor comparison error"
    }
