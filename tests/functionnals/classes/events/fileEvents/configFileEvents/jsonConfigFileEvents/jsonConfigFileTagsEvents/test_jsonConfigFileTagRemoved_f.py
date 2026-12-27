"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileTagRemoved
    target = JsonConfigFileTarget()
