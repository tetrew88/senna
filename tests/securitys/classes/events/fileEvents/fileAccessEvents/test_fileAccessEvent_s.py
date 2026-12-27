"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileAccessEvent
    target = FileTarget()
