"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.incompatibleDomicileMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleDomicileMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleDomicileMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleDomicileMonitorComparison
    target = DomicileMonitorTarget()
    mothers = (IncompatibleMonitorComparison, DomicileMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileMonitorComparisonError",
        "event": "incompatible domicile monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible domicile monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible domicile monitor comparison error"
    }