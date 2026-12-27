"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileInspected
    target = JsonConfigFileTarget()
