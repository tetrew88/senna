"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonConfigFile
    target = JsonConfigFileTarget()
