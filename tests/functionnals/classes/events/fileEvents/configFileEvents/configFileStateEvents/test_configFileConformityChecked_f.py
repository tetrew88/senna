"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileConformityChecked
    target = ConfigFileTarget()
