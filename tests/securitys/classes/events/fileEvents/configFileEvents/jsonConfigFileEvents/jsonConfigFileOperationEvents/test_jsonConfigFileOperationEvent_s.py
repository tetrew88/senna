"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileOperationEvent
    target = JsonConfigFileTarget()
