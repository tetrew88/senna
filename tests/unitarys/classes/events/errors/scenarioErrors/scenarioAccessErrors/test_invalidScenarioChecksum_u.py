"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.invalidScenarioChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidScenarioChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidScenarioChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidScenarioChecksum
    target = ScenarioTarget()
    mothers = (ScenarioAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioAccessError",
        "event": "invalid scenario checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid scenario checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid scenario checksum error"
    }
