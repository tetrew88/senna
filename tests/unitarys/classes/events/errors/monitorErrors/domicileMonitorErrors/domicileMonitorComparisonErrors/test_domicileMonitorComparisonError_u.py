"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.domicileMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_domicileMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = DomicileMonitorComparisonError
    target = DomicileMonitorTarget()
    mothers = (MonitorComparisonError, DomicileMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileMonitorComparisonError",
        "event": "domicile monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor comparison error"
    }