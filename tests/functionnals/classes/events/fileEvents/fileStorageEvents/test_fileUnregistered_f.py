"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileUnregistered
    target = FileTarget()
