"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileValidityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileValidityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileValidityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileValidityChecked
    target = ConfigFileTarget()
