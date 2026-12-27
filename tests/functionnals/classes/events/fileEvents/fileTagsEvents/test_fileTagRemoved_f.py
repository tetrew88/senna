"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileTagRemoved
    target = FileTarget()
