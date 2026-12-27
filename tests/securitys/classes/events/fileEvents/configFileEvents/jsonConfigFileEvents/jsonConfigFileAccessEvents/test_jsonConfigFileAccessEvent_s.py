"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileAccessEvent
    target = JsonConfigFileTarget()
