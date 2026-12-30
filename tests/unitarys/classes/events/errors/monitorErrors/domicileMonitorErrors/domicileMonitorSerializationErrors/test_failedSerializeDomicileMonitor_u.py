"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorSerializationErrors.failedSerializeDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedSerializeMonitor, DomicileMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileMonitorSerializationError",
        "event": "failed serialize domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize domicile monitor error"
    }