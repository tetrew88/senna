"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorSerializationErrors.failedDeserializeScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedDeserializeMonitor, ScenarioMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioMonitorSerializationError",
        "event": "failed deserialize scenario monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize scenario monitor error"
    }
