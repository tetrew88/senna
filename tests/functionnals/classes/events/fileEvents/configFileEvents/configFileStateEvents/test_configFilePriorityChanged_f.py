"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFilePriorityChanged
    target = ConfigFileTarget()
