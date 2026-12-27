"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedCheckEncryptedConfigFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileConformity
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileConformity, FailedCheckConfigFileConformity, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedConfigFileStateError",
        "event": "failed check encrypted config file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file conformity error"
    }
