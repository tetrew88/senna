"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileLockedError
    target = FileTarget()
