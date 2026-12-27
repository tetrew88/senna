"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileInitialized
    target = FileTarget()
