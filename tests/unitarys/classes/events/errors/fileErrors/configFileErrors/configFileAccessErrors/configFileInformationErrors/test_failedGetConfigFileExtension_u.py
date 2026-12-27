"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileExtension
    target = ConfigFileTarget()
    mothers = (FailedGetFileExtension, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get config file extension error"
    }
