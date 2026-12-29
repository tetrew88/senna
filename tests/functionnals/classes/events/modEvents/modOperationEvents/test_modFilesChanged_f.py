"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modFilesChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_modFilesChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModFilesChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModFilesChanged
    target = ModTarget()
