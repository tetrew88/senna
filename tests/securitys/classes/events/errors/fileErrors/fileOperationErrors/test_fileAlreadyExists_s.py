"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileAlreadyExists
    target = FileTarget()
