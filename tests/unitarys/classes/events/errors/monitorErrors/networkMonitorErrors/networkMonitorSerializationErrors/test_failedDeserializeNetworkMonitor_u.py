"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorSerializationErrors.failedDeserializeNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedDeserializeMonitor, NetworkMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkMonitorSerializationError",
        "event": "failed deserialize network monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize network monitor error"
    }
