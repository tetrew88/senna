"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileNotFound
    target = JsonConfigFileTarget()
