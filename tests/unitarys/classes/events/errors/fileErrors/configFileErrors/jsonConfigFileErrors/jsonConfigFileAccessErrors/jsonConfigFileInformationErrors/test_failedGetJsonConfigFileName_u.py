"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileName
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileName, FailedGetConfigFileName, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file name error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file name error"
    }
