"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileRegistered
    target = JsonConfigFileTarget()
