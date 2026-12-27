"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileWriteEvents.fileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileWriteEvent
    target = FileTarget()
