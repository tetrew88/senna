"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileError
    target = JsonConfigFileTarget()
