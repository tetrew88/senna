"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileExpired
    target = FileTarget()
