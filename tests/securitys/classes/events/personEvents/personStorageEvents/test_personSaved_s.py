"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_personSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonSaved
    target = PersonTarget()
