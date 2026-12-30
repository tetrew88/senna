"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorSerializationErrors.failedDeserializeDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedDeserializeMonitor, DomicileMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileMonitorSerializationError",
        "event": "failed deserialize domicile monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize domicile monitor error"
    }