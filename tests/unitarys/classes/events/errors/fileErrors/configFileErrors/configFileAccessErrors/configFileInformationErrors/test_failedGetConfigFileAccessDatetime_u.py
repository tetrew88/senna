"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileAccessDatetime
    target = ConfigFileTarget()
    mothers = (FailedGetFileAccessDatetime, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get config file access datetime error"
    }
