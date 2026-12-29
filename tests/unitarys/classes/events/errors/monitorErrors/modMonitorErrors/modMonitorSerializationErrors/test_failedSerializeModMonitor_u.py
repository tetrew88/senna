"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorSerializationErrors.failedSerializeModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeModMonitor
    target = ModMonitorTarget()
    mothers = (FailedSerializeMonitor, ModMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modMonitorSerializationError",
        "event": "failed serialize mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize mod monitor error"
    }
