"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileCompletenessChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileCompletenessChecked
    target = JsonConfigFileTarget()
