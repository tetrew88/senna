"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileExpired
    target = ConfigFileTarget()
