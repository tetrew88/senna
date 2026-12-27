"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileUnlocked
    target = JsonConfigFileTarget()
