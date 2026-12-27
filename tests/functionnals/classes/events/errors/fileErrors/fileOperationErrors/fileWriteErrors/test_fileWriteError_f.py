"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.fileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileWriteError
    target = FileTarget()
