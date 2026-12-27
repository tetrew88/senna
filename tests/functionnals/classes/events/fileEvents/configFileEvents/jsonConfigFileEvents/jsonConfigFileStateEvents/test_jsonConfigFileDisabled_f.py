"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileDisabled
    target = JsonConfigFileTarget()
