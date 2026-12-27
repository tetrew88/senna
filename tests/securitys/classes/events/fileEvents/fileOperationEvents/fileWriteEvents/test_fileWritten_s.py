"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileWriteEvents.fileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileWritten
    target = FileTarget()
