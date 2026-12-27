"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileLocked
    target = JsonConfigFileTarget()
