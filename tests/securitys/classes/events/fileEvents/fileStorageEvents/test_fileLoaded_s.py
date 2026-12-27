"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileLoaded
    target = FileTarget()
