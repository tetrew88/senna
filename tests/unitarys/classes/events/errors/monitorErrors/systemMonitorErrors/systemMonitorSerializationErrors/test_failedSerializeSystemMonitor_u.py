"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorSerializationErrors.failedSerializeSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedSerializeMonitor, SystemMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemMonitorSerializationError",
        "event": "failed serialize system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize system monitor error"
    }
