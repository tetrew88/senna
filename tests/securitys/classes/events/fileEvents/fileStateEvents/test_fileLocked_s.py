"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileLocked
    target = FileTarget()
