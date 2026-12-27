"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileUpdated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileUpdated, ConfigFileUpdated, EncryptedConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleEvent",
        "event": "encrypted config file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file updated event"
    }
