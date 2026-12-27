"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemUnregistered
    target = SystemTarget()
