"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileAccessDenied
    target = ConfigFileTarget()
