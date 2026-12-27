"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileSerialized
    target = ConfigFileTarget()
