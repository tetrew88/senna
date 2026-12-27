"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorComparisonEvents.systemMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_systemMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SystemMonitorComparisonEvent
    target = SystemMonitorTarget()
    mothers = (MonitorComparisonEvent, SystemMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemMonitorComparisonEvent",
        "event": "system monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a system monitor comparison event"
    }
