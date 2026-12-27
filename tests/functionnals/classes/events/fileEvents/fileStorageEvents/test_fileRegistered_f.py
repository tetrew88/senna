"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileRegistered
    target = FileTarget()
