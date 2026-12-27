"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidJsonConfigFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidJsonConfigFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidJsonConfigFileChecksum
    target = JsonConfigFileTarget()
