"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileEvent
    target = JsonConfigFileTarget()
