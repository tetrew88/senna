"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessRegistered
    target = PersonAccessTarget()
