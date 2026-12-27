"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileStateError
    target = ConfigFileTarget()
