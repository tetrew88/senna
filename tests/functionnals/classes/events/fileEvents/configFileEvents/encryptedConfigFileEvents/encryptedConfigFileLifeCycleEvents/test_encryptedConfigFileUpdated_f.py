"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileUpdated
    target = EncryptedConfigFileTarget()
