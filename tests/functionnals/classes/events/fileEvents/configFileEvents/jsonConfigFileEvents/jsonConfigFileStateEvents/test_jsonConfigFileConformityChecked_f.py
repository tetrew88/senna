"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileConformityChecked
    target = JsonConfigFileTarget()
