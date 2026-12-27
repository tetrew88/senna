"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileTagAdded
    target = FileTarget()
