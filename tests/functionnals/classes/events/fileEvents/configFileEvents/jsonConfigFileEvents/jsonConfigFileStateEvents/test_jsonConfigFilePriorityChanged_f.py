"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFilePriorityChanged
    target = JsonConfigFileTarget()
