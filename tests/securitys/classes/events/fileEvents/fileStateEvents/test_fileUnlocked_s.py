"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileUnlocked
    target = FileTarget()
