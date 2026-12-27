"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileNotFound
    target = FileTarget()
