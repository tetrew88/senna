"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileActiveError
    target = FileTarget()
