"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.jsonConfigFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileStorageError
    target = JsonConfigFileTarget()
