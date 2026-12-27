"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.configFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileStorageError
    target = ConfigFileTarget()
