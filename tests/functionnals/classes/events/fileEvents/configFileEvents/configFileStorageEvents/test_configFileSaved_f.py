"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileSaved
    target = ConfigFileTarget()
