"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileError
    target = FileTarget()
