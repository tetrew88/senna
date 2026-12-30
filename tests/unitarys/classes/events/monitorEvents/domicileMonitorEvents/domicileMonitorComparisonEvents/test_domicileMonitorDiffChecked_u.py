"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorComparisonEvents.domicileMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_domicileMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = DomicileMonitorDiffChecked
    target = DomicileMonitorTarget()
    mothers = (MonitorDiffChecked, DomicileMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileMonitorComparisonEvent",
        "event": "domicile monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor diff checked event"
    }