"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessUnregistered
    target = PersonAccessTarget()
