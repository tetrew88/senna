"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonFileValidity
    target = JsonFileTarget()
    mothers = (JsonFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonFileInformationError",
        "event": "failed check json file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check json file validity error"
    }
