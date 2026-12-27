"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileActivated
    target = ConfigFileTarget()
