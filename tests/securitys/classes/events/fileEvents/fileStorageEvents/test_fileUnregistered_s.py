"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileUnregistered
    target = FileTarget()
