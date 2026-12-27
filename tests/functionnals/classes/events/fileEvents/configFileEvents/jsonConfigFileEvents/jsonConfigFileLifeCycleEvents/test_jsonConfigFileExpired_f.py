"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileExpired
    target = JsonConfigFileTarget()
