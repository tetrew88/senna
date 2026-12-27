"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileCloned
    target = ConfigFileTarget()
