"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.encryptedConfigFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileManipulationError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileManipulationError, ConfigFileManipulationError, EncryptedConfigFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "encryptedConfigFileManipulationError",
        "event": "encrypted config file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted config file manipulation error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file manipulation error of the core"
    }
