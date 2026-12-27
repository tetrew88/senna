"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFilePriorityChanged
    target = JsonConfigFileTarget()
