"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileStateEvent
    target = JsonConfigFileTarget()
