"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileNotConform
    target = FileTarget()
