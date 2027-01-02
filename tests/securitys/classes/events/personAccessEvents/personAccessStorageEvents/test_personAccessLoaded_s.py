"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessLoaded
    target = PersonAccessTarget()
