"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileDeleted
    target = ConfigFileTarget()
