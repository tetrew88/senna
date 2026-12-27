"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileSize
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileSize, FailedGetConfigFileSize, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file size error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file size error"
    }
