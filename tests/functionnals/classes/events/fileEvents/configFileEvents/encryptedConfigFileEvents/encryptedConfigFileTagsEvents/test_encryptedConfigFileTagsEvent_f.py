"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileTagsEvent
    target = EncryptedConfigFileTarget()
