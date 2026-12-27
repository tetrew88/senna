"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorSerializationErrors.processMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorSerializationError
    target = ProcessMonitorTarget()
    mothers = (MonitorSerializationError, ProcessMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processMonitorSerializationError",
        "event": "process monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a process monitor serialization error"
    }
