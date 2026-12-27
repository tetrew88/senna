"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.encryptedConfigFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileLifeCycleError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileLifeCycleError, ConfigFileLifeCycleError, EncryptedConfigFileError)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleError",
        "event": "encrypted config file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted config file life cycle error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file life cycle error of the core"
    }
