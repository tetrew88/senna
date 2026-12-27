"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.fileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileTagsError
    target = FileTarget()
