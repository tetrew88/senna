"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileOperationError
    target = FileTarget()
