"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileTimeToLiveResetted
    target = EncryptedConfigFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (EncryptedFileTimeToLiveResetted, ConfigFileTimeToLiveResetted, EncryptedConfigFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "encryptedConfigFileLifeCycleEvent",
        "event": "encrypted config file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file time to live resetted event"
    }
