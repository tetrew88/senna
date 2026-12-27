"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileStorageEvent
    target = ConfigFileTarget()
