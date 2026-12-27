"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileDeserialized
    target = ConfigFileTarget()
