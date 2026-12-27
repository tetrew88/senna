"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileEvent
    target = FileTarget()
