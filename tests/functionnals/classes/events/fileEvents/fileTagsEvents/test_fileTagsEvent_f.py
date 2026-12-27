"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileTagsEvent
    target = FileTarget()
