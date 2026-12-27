"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileUnregistered
    target = JsonConfigFileTarget()
