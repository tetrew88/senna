"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileSaved
    target = JsonConfigFileTarget()
