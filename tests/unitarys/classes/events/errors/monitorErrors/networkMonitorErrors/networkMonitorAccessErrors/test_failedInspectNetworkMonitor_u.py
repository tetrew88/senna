"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.failedInspectNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedInspectMonitor, NetworkMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "networkMonitorAccessError",
        "event": "failed inspect network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect network monitor error"
    }
