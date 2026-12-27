"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileAccessDatetime
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileAccessDatetime, FailedGetConfigFileAccessDatetime, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file access datetime error"
    }
