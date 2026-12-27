"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorSerializationErrors.failedDeserializeMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeMonitor
    target = MonitorTarget()
    mothers = (MonitorSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "monitorSerializationError",
        "event": "failed deserialize monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize monitor error"
    }
