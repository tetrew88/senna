"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemRegistered
    target = SystemTarget()
