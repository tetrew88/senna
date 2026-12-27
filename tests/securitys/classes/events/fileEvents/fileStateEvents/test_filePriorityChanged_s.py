"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.filePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_filePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FilePriorityChanged
    target = FileTarget()
