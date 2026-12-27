"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileEvent
    target = JsonFileTarget()
