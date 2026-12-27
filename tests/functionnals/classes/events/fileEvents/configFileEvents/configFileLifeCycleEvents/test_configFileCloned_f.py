"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileCloned
    target = ConfigFileTarget()
