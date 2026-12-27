"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileLockedError
    target = FileTarget()
