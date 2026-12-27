"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.missingConfigFileKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_missingConfigFileKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MissingConfigFileKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MissingConfigFileKeys
    target = ConfigFileTarget()
