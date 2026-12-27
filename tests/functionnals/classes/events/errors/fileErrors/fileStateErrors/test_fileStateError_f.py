"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileStateError
    target = FileTarget()
