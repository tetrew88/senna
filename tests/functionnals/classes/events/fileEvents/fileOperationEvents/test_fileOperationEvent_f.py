"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileOperationEvent
    target = FileTarget()
