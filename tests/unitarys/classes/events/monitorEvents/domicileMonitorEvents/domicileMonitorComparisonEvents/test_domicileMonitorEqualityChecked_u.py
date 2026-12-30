"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorComparisonEvents.domicileMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_domicileMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = DomicileMonitorEqualityChecked
    target = DomicileMonitorTarget()
    mothers = (MonitorEqualityChecked, DomicileMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileMonitorComparisonEvent",
        "event": "domicile monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor equality checked event"
    }