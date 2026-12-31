"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.invalidScenarioTriggerChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidScenarioTriggerChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidScenarioTriggerChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidScenarioTriggerChecksum
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioTriggerAccessError",
        "event": "invalid scenario trigger checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid scenario trigger checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid scenario trigger checksum error"
    }
