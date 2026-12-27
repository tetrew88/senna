"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileTagAdded
    target = JsonConfigFileTarget()
