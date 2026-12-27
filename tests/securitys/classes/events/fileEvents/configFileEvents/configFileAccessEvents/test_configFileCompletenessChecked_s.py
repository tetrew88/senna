"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileCompletenessChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileCompletenessChecked
    target = ConfigFileTarget()
