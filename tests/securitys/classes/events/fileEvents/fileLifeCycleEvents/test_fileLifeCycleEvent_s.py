"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileLifeCycleEvent
    target = FileTarget()
