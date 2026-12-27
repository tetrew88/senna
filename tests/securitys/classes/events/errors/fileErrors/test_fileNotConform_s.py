"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileNotConform
    target = FileTarget()
