"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.invalidScenarioActionChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidScenarioActionChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidScenarioActionChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidScenarioActionChecksum
    target = ScenarioActionTarget()
    mothers = (ScenarioActionAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioActionAccessError",
        "event": "invalid scenario action checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid scenario action checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid scenario action checksum error"
    }
