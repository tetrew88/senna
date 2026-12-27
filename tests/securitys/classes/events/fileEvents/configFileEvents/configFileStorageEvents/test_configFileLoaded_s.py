"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileLoaded
    target = ConfigFileTarget()
