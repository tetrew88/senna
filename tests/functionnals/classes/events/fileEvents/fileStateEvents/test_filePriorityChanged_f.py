"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.filePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_filePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FilePriorityChanged
    target = FileTarget()
