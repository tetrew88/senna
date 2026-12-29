"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorComparisonEvents.applicationMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_applicationMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ApplicationMonitorComparisonEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorComparisonEvent, ApplicationMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationMonitorComparisonEvent",
        "event": "application monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor comparison event",
        "classDescription": "class contained all basic information/functinality of an application monitor comparison event"
    }
