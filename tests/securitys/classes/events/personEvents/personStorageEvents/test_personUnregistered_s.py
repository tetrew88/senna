"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_personUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonUnregistered
    target = PersonTarget()
