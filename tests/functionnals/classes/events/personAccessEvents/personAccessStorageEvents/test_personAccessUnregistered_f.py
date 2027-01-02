"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessUnregistered
    target = PersonAccessTarget()
