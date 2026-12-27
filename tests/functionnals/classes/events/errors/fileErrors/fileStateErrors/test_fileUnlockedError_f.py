"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileUnlockedError
    target = FileTarget()
