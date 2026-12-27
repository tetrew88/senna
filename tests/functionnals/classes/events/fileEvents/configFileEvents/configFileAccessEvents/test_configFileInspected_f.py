"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileInspected
    target = ConfigFileTarget()
