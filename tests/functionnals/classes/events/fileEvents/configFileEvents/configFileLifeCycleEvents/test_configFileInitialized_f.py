"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileInitialized
    target = ConfigFileTarget()
