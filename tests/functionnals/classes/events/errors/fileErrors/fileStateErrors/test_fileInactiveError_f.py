"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileInactiveError
    target = FileTarget()
