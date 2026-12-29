"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorSerializationErrors.modMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorSerializationError
    target = ModMonitorTarget()
    mothers = (MonitorSerializationError, ModMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modMonitorSerializationError",
        "event": "mod monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a mod monitor serialization error"
    }
