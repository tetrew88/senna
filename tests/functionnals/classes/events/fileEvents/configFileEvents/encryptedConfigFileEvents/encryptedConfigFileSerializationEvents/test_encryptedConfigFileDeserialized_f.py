"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileSerializationEvents.encryptedConfigFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileDeserialized
    target = EncryptedConfigFileTarget()
