"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileInspected
    target = JsonConfigFileTarget()
