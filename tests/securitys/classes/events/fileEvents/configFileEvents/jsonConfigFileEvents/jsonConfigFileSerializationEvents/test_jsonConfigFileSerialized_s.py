"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileSerialized
    target = JsonConfigFileTarget()
