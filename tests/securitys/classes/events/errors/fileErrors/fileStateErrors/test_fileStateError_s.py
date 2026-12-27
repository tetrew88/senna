"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileStateError
    target = FileTarget()
