"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileAttributeNotConform
    target = FileTarget()
