"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileWriteEvents.fileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileWriteEvent
    target = FileTarget()
