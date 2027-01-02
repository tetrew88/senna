"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessRegistered
    target = PersonAccessTarget()
