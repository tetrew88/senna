"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonConfigFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonConfigFileExistence
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileExistence, FailedCheckConfigFileExistence, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed check json config file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file existence error"
    }
