"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileTagAdded
    target = FileTarget()
