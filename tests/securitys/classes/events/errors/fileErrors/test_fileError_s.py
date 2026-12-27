"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileError
    target = FileTarget()
