"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_personRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonRegistered
    target = PersonTarget()
