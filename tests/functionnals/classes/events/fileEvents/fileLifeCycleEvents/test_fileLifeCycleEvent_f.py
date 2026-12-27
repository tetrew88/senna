"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileLifeCycleEvent
    target = FileTarget()
