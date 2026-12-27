"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileBaseName
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileBaseName, FailedGetConfigFileBaseName, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file base name error"
    }
