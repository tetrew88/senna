"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileLocked
    target = JsonConfigFileTarget()
