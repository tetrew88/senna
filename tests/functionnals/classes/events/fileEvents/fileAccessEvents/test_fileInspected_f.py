"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileInspected
    target = FileTarget()
