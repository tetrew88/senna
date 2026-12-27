"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileAccessDenied
    target = FileTarget()
