"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.invalidScenarioConditionChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidScenarioConditionChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidScenarioConditionChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidScenarioConditionChecksum
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioConditionAccessError",
        "event": "invalid scenario condition checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid scenario condition checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid scenario condition checksum error"
    }
