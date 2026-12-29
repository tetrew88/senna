"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorSerializationErrors.eventMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorSerializationError
    target = EventMonitorTarget()
    mothers = (MonitorSerializationError, EventMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventMonitorSerializationError",
        "event": "event monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event monitor serialization error",
        "classDescription": "class contained all basic information/functinality of an event monitor serialization error"
    }
