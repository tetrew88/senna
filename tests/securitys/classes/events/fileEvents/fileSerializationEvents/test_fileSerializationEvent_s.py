"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileSerializationEvent
    target = FileTarget()
