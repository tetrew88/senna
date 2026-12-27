"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileStateEvent
    target = FileTarget()
