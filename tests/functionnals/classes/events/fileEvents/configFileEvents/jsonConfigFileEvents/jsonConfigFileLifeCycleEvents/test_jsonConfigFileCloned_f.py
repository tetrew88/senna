"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileCloned
    target = JsonConfigFileTarget()
