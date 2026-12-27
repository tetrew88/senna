"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileSaved
    target = FileTarget()
