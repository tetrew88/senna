"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileCreated
    target = ConfigFileTarget()
