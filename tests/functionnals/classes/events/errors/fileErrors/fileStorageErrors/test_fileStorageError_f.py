"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.fileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileStorageError
    target = FileTarget()
