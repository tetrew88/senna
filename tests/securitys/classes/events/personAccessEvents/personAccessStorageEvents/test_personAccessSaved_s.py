"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessSaved
    target = PersonAccessTarget()
