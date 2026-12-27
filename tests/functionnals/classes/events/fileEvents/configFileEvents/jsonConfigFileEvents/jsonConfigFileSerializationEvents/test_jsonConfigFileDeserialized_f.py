"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileDeserialized
    target = JsonConfigFileTarget()
