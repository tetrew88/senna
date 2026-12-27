"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileDisabled
    target = ConfigFileTarget()
