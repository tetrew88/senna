"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileModificationDenied
    target = FileTarget()
