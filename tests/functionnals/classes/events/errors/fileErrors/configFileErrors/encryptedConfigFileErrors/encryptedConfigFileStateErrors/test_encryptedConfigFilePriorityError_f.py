"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFilePriorityError
    target = EncryptedConfigFileTarget()
