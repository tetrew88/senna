"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileInitialized
    target = FileTarget()
