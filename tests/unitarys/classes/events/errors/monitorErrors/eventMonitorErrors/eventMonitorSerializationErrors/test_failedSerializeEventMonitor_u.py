"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorSerializationErrors.failedSerializeEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedSerializeMonitor, EventMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventMonitorSerializationError",
        "event": "failed serialize event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize event monitor error"
    }
