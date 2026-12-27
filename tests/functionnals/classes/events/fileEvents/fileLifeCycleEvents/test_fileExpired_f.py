"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileExpired
    target = FileTarget()
