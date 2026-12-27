"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileTagAdded
    target = ConfigFileTarget()
