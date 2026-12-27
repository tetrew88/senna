"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileReadOnlyError
    target = FileTarget()
