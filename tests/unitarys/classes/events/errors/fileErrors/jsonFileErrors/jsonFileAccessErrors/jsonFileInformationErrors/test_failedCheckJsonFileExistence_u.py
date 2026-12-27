"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonFileExistence
    target = JsonFileTarget()
    mothers = (FailedCheckFileExistence, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonFileInformationError",
        "event": "failed check json file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check json file existence error"
    }
