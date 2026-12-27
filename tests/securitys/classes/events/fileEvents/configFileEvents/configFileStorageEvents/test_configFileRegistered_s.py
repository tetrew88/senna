"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileRegistered
    target = ConfigFileTarget()
