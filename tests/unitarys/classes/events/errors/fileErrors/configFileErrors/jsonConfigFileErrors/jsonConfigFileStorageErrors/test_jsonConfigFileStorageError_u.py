"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.jsonConfigFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileStorageError
    target = JsonConfigFileTarget()
    mothers = (JsonFileStorageError, ConfigFileStorageError, JsonConfigFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "jsonConfigFileStorageError",
        "event": "json config file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json config file storage error",
        "classDescription": "class contained all basic information/functinality of all json config file storage error of the core"
    }
