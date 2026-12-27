"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorSerializationErrors.failedSerializeMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeMonitor
    target = MonitorTarget()
    mothers = (MonitorSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "monitorSerializationError",
        "event": "failed serialize monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize monitor error"
    }
