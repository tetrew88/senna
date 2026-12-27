"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.encryptedConfigFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileLifeCycleError
    target = EncryptedConfigFileTarget()
