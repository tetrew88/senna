"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileInspected
    target = ConfigFileTarget()
