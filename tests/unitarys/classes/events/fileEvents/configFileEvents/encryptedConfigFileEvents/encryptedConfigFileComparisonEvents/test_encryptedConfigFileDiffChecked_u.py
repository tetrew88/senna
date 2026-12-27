"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileComparisonEvents.encryptedConfigFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedConfigFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = EncryptedConfigFileDiffChecked
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileDiffChecked, ConfigFileDiffChecked, EncryptedConfigFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedConfigFileComparisonEvent",
        "event": "encrypted config file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file diff checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file diff checked event"
    }
