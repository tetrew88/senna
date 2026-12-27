"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileUnlockedError
    target = JsonConfigFileTarget()
