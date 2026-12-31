"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.invalidScenarioMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidScenarioMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidScenarioMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidScenarioMonitorChecksum
    target = ScenarioMonitorTarget()
    mothers = (InvalidMonitorChecksum, ScenarioMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioMonitorAccessError",
        "event": "invalid scenario monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid scenario monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid scenario monitor checksum error"
    }
