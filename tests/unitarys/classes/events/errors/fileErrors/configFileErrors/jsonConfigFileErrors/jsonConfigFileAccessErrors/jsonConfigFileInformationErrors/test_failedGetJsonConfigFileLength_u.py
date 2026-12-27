"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileLength import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileLength_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileLength

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileLength
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileLength, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file length",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file length error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file length error"
    }
