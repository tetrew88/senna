"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_processUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessUnregistered
    target = ProcessTarget()
