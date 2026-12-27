"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileExpired
    target = JsonConfigFileTarget()
