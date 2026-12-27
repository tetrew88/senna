"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileCreationDatetime
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileCreationDatetime, FailedGetConfigFileCreationDatetime, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file creation datetime error"
    }
