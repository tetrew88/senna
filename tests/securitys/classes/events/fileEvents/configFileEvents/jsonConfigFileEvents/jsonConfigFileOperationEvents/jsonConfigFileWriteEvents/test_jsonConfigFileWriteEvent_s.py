"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileWriteEvent
    target = JsonConfigFileTarget()
