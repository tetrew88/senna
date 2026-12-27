"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileAccessError
    target = JsonConfigFileTarget()
