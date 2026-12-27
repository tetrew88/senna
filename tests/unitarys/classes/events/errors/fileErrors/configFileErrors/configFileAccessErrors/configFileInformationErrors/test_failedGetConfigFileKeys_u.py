"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileKeys
    target = ConfigFileTarget()
    mothers = (ConfigFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file keys",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file keys error",
        "classDescription": "class contained all basic information/functinality of a failed get config file keys error"
    }
