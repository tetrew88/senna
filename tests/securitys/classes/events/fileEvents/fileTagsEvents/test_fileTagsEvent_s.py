"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileTagsEvent
    target = FileTarget()
