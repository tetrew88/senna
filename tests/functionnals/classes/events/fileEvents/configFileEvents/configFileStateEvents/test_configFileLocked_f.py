"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileLocked
    target = ConfigFileTarget()
