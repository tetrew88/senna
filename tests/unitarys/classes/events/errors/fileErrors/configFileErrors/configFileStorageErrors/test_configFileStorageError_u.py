"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.configFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileStorageError
    target = ConfigFileTarget()
    mothers = (FileStorageError, ConfigFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "configFileStorageError",
        "event": "config file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of config file storage error",
        "classDescription": "class contained all basic information/functinality of all config file storage error of the core"
    }
