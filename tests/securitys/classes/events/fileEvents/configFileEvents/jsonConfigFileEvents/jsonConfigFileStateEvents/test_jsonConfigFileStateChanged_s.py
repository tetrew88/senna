"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileStateChanged
    target = JsonConfigFileTarget()
