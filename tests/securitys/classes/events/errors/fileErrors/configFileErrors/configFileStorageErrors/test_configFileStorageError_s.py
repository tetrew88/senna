"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.configFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileStorageError
    target = ConfigFileTarget()
