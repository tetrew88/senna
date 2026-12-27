"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileModificationDenied
    target = EncryptedConfigFileTarget()
