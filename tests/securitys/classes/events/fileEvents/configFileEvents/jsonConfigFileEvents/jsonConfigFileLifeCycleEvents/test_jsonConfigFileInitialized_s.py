"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileInitialized
    target = JsonConfigFileTarget()
