"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonConfigFileChecksum
    target = JsonConfigFileTarget()
