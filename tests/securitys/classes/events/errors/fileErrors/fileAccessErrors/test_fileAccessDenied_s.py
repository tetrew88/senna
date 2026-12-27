"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileAccessDenied
    target = FileTarget()
