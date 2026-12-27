"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileTagsUpdated
    target = JsonConfigFileTarget()
