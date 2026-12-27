"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorComparisonEvents.networkMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_networkMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = NetworkMonitorDiffChecked
    target = NetworkMonitorTarget()
    mothers = (MonitorDiffChecked, NetworkMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkMonitorComparisonEvent",
        "event": "network monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a network monitor diff checked event"
    }
