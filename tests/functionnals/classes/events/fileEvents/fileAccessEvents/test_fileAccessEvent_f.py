"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileAccessEvent
    target = FileTarget()
