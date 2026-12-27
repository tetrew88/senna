"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileActivated
    target = ConfigFileTarget()
