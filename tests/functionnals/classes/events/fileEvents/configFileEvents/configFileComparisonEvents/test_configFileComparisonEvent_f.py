"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileComparisonEvent
    target = ConfigFileTarget()
