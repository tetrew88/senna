"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileDeserialized
    target = ConfigFileTarget()
