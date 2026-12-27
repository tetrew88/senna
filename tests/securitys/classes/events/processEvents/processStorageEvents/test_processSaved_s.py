"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_processSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessSaved
    target = ProcessTarget()
