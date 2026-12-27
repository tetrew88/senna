"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileDisabled
    target = ConfigFileTarget()
