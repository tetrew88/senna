"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileStateChanged
    target = JsonConfigFileTarget()
