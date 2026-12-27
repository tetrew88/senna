"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileOperationError
    target = FileTarget()
