"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.missingJsonConfigFileKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_missingJsonConfigFileKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MissingJsonConfigFileKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MissingJsonConfigFileKeys
    target = JsonConfigFileTarget()
