"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileStorageEvent
    target = JsonConfigFileTarget()
