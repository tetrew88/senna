"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileAccessError
    target = FileTarget()
