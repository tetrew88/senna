"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileActivated
    target = JsonConfigFileTarget()
