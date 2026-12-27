"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileLoaded
    target = JsonConfigFileTarget()
