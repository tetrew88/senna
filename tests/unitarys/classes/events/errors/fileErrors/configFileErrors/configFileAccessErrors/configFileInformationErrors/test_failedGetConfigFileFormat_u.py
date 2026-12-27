"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileFormat import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileFormat_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileFormat

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileFormat
    target = ConfigFileTarget()
    mothers = (ConfigFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file format",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file format error",
        "classDescription": "class contained all basic information/functinality of a failed get config file format error"
    }
