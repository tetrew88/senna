"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorSerializationErrors.domicileMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorSerializationError
    target = DomicileMonitorTarget()
    mothers = (MonitorSerializationError, DomicileMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileMonitorSerializationError",
        "event": "domicile monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor serialization error"
    }