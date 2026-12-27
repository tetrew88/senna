"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileTagRemoved
    target = FileTarget()
