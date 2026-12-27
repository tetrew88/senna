"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileRegistered
    target = FileTarget()
