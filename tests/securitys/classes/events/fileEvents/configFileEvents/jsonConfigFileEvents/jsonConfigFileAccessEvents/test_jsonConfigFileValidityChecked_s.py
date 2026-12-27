"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileValidityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileValidityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileValidityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileValidityChecked
    target = JsonConfigFileTarget()
