"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileStorageEvent
    target = FileTarget()
