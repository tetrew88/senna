"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileUnlockedError
    target = FileTarget()
