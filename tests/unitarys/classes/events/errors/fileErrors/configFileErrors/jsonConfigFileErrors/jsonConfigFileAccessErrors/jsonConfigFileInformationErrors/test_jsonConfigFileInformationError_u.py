"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.jsonConfigFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileInformationError
    target = JsonConfigFileTarget()
    mothers = (JsonFileInformationError, ConfigFileInformationError, JsonConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "json config file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json config file information error",
        "classDescription": "class contained all basic information/functinality of a json config file information error"
    }
