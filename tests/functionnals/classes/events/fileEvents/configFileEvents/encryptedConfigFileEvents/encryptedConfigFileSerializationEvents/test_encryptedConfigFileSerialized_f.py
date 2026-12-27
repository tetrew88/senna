"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileSerializationEvents.encryptedConfigFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileSerialized
    target = EncryptedConfigFileTarget()
