"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileOperationEvent
    target = JsonFileTarget()
