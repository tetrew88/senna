"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileTagRemoved
    target = ConfigFileTarget()
