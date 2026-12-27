"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileUnlockedError
    target = JsonConfigFileTarget()
