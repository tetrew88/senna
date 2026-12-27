"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileTagsEvent
    target = EncryptedConfigFileTarget()
