"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileInspected
    target = FileTarget()
