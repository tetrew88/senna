"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileDeserialized
    target = JsonConfigFileTarget()
