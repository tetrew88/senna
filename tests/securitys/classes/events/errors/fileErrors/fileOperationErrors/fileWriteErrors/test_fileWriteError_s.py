"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.fileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileWriteError
    target = FileTarget()
