"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorAccessEvents.scenarioMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ScenarioMonitorChecksumVerified
    target = ScenarioMonitorTarget()
    mothers = (MonitorChecksumVerified, ScenarioMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioMonitorAccessEvent",
        "event": "scenario monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor checksum verified event"
    }
