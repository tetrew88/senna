"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileAccessError
    target = FileTarget()
