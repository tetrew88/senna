"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedChangeEncryptedConfigFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeEncryptedConfigFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeEncryptedConfigFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeEncryptedConfigFileState
    target = EncryptedConfigFileTarget()
    mothers = (FailedChangeEncryptedFileState, FailedChangeConfigFileState, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedConfigFileStateError",
        "event": "failed change encrypted config file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change encrypted config file state error",
        "classDescription": "class contained all basic information/functinality of a failed change encrypted config file state error"
    }
