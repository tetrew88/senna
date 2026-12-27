"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorSerializationErrors.networkMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorSerializationError
    target = NetworkMonitorTarget()
    mothers = (MonitorSerializationError, NetworkMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkMonitorSerializationError",
        "event": "network monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a network monitor serialization error"
    }
