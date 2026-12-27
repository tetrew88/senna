"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileTagsEvent
    target = JsonConfigFileTarget()
