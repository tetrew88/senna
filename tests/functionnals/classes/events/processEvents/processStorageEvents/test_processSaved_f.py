"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_processSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessSaved
    target = ProcessTarget()
