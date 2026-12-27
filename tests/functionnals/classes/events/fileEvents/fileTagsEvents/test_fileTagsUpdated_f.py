"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileTagsUpdated
    target = FileTarget()
