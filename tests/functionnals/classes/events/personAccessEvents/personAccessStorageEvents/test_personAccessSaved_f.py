"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessSaved
    target = PersonAccessTarget()
