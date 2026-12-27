"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileCreationDatetime
    target = ConfigFileTarget()
    mothers = (FailedGetFileCreationDatetime, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get config file creation datetime error"
    }
