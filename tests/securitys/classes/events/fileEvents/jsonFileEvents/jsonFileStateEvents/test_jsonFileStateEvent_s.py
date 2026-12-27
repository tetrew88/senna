"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileStateEvent
    target = JsonFileTarget()
