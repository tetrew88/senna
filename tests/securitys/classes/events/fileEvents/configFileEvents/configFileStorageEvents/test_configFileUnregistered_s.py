"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileUnregistered
    target = ConfigFileTarget()
