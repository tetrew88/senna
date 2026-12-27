"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileUnlocked
    target = FileTarget()
