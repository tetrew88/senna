"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileSerialized
    target = JsonConfigFileTarget()
