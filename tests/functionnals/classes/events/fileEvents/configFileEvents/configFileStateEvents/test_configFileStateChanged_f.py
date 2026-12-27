"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileStateChanged
    target = ConfigFileTarget()
