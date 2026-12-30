"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorComparisonEvents.domicileMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_domicileMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = DomicileMonitorComparisonEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorComparisonEvent, DomicileMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileMonitorComparisonEvent",
        "event": "domicile monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor comparison event"
    }