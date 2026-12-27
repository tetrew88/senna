"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.encryptedConfigFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileExpiredError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileExpiredError, ConfigFileExpiredError, EncryptedConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleError",
        "event": "encrypted config file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of encrypted config file expired error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file expired error"
    }
