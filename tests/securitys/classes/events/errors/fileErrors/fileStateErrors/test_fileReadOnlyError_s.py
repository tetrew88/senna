"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileReadOnlyError
    target = FileTarget()
