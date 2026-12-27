"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorSerializationErrors.systemMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorSerializationError
    target = SystemMonitorTarget()
    mothers = (MonitorSerializationError, SystemMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemMonitorSerializationError",
        "event": "system monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a system monitor serialization error"
    }
