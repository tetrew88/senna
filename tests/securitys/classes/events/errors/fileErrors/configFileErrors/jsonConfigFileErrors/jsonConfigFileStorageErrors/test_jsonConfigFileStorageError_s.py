"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.jsonConfigFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileStorageError
    target = JsonConfigFileTarget()
