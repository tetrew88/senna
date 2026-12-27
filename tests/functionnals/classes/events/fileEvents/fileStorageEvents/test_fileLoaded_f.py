"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileLoaded
    target = FileTarget()
