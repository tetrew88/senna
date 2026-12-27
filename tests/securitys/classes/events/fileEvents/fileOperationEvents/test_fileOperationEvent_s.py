"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileOperationEvent
    target = FileTarget()
