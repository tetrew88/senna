"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileSaved
    target = FileTarget()
