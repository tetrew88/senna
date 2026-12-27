"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileWriteEvent
    target = JsonFileTarget()
