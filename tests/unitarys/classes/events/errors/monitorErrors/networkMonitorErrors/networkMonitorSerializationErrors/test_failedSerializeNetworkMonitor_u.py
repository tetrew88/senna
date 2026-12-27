"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorSerializationErrors.failedSerializeNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedSerializeMonitor, NetworkMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkMonitorSerializationError",
        "event": "failed serialize network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize network monitor error"
    }
