"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileActiveError
    target = FileTarget()
