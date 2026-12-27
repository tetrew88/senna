"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileTagsEvent
    target = ConfigFileTarget()
