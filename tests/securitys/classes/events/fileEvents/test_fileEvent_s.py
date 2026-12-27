"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileEvent
    target = FileTarget()
