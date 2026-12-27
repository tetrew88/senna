"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileTimeToLiveUpdated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileTimeToLiveUpdated, ConfigFileTimeToLiveUpdated, EncryptedConfigFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "encryptedConfigFileLifeCycleEvent",
        "event": "encrypted config file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file time to live updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file time to live updated event"
    }
