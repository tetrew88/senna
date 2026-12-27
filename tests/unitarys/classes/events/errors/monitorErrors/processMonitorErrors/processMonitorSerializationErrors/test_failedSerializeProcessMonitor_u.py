"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorSerializationErrors.failedSerializeProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedSerializeMonitor, ProcessMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processMonitorSerializationError",
        "event": "failed serialize process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize process monitor error"
    }
