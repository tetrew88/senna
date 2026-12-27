"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.missingEncryptedConfigFileKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_missingEncryptedConfigFileKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MissingEncryptedConfigFileKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MissingEncryptedConfigFileKeys
    target = EncryptedConfigFileTarget()
    mothers = (MissingConfigFileKeys, EncryptedConfigFileAccessError)
    defaultValues = {
        "missingKeys": [],
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileAccessError",
        "event": "missing encrypted config file keys",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of missing encrypted config file keys error",
        "classDescription": "class contained all basic information/functinality of a missing encrypted config file keys error"
    }
