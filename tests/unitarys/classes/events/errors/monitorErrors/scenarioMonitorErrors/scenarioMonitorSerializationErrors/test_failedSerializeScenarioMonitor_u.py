"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorSerializationErrors.failedSerializeScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedSerializeMonitor, ScenarioMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioMonitorSerializationError",
        "event": "failed serialize scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize scenario monitor error"
    }
