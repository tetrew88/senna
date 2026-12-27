"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileInitialized
    target = JsonConfigFileTarget()
