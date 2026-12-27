"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileLocked
    target = FileTarget()
