"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileInactiveError
    target = FileTarget()
