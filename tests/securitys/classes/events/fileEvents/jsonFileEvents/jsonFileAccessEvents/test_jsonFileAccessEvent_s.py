"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileAccessEvent
    target = JsonFileTarget()
