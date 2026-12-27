"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.fileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileStorageError
    target = FileTarget()
