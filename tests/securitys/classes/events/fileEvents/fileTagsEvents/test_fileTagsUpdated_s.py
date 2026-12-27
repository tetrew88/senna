"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileTagsUpdated
    target = FileTarget()
