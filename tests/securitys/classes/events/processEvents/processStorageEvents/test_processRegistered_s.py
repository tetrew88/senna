"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_processRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessRegistered
    target = ProcessTarget()
