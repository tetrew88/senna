"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileAttributeNotConform
    target = FileTarget()
