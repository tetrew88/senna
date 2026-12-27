"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileActiveError
    target = ConfigFileTarget()
