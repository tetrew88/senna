"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileSerialized
    target = ConfigFileTarget()
