"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileTagRemoved
    target = EncryptedConfigFileTarget()
