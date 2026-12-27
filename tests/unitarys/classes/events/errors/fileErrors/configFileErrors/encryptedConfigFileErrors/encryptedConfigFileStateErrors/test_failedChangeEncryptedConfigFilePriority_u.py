"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedChangeEncryptedConfigFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeEncryptedConfigFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeEncryptedConfigFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeEncryptedConfigFilePriority
    target = EncryptedConfigFileTarget()
    mothers = (FailedChangeEncryptedFilePriority, FailedChangeConfigFilePriority, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "encryptedConfigFileStateError",
        "event": "failed change encrypted config file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change encrypted config file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change encrypted config file priority error"
    }
